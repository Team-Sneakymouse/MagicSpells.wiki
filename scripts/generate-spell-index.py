#!/usr/bin/env python3
"""Generate MagicSpells.wiki/spell-index.json from Java spell classes + wiki pages.

Works from the workspace root or from MagicSpells.wiki/scripts/.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
WIKI_ROOT = SCRIPT_DIR.parent
WORKSPACE_ROOT = WIKI_ROOT.parent
SPELLS_JAVA = (
    WORKSPACE_ROOT
    / "MagicSpells"
    / "core"
    / "src"
    / "main"
    / "java"
    / "com"
    / "nisovin"
    / "magicspells"
    / "spells"
)
OUT_PATH = WIKI_ROOT / "spell-index.json"

CLASS_RE = re.compile(
    r"\b(?:public\s+)?(?P<abstract>abstract\s+)?(?P<kind>class|interface|enum)\s+"
    r"(?P<name>\w+Spell)\b"
)
SPELL_CLASS_FENCE_RE = re.compile(
    r"spell-class:\s*[\"'](?P<sc>\.[^\"']+)[\"']",
    re.IGNORECASE,
)
GET_CONFIG_RE = re.compile(
    r"""(?P<method>getConfigData[A-Za-z0-9]*|getConfig(?!Data)[A-Za-z0-9]*)"""
    r"""\(\s*"(?P<key>[^"]+)"\s*[,)]""",
)
# ConfigDataUtil.getFoo(..., "key" ...) or path ending in ."key"
CONFIG_DATA_UTIL_RE = re.compile(
    r"""ConfigDataUtil\.[A-Za-z0-9]+\s*\([^;]{0,200}?"""
    r"""(?:"""
    r"""["'](?P<key1>[a-z0-9][a-z0-9_.-]*)["']"""
    r"""|"""
    r"""internalName\s*\+\s*["']\.(?P<key2>[a-z0-9][a-z0-9_.-]*)["']"""
    r"""|"""
    r"""["']spells\."\s*\+\s*internalName\s*\+\s*["']\.(?P<key3>[a-z0-9][a-z0-9_.-]*)["']"""
    r""")""",
    re.DOTALL,
)
REDIRECT_RE = re.compile(
    r"(?i)duplicate title|use\s+\[\[|redirect|moved to",
)


@dataclass
class JavaOption:
    key: str
    config_data: bool = False


@dataclass
class WikiOption:
    key: str
    config_data: bool | None = None


@dataclass
class SpellInfo:
    class_name: str
    spell_class: str
    category: str
    java_path: Path
    java_options: dict[str, JavaOption] = field(default_factory=dict)
    wiki: str | None = None
    wiki_options: dict[str, WikiOption] = field(default_factory=dict)


def camel_to_hyphen(name: str) -> str:
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1-\2", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", s)
    return s


def category_and_spell_class(java_path: Path) -> tuple[str, str]:
    rel = java_path.relative_to(SPELLS_JAVA)
    parts = list(rel.parts[:-1])  # package segments under spells/
    class_name = rel.stem
    if parts and parts[0] in {"instant", "targeted", "buff", "command", "passive"}:
        category = parts[0]
    else:
        category = "general"
    spell_class = "." + ".".join(parts + [class_name]) if parts else f".{class_name}"
    return category, spell_class


def is_concrete_spell_class(text: str, path: Path) -> str | None:
    """Return class name if this file defines a concrete *Spell class."""
    m = CLASS_RE.search(text)
    if not m:
        return None
    if m.group("kind") != "class":
        return None
    if m.group("abstract"):
        return None
    name = m.group("name")
    if path.stem != name:
        # File name should match the primary type.
        return None
    return name


def extract_java_options(text: str) -> dict[str, JavaOption]:
    opts: dict[str, JavaOption] = {}

    def add(key: str, config_data: bool) -> None:
        # Nested path fragments (MenuSpell options.<name>.slot) — keep leaf-ish keys
        # but also full relative keys when useful.
        key = key.strip().strip(".")
        if not key or key.endswith("."):
            return
        # Skip purely dynamic path prefixes used as concatenation bases.
        if key in {"options", "spells"}:
            return
        existing = opts.get(key)
        if existing is None:
            opts[key] = JavaOption(key=key, config_data=config_data)
        elif config_data:
            existing.config_data = True

    for m in GET_CONFIG_RE.finditer(text):
        method = m.group("method")
        key = m.group("key")
        # getConfigSpellFilter("") / empty keys
        if not key:
            continue
        is_data = method.startswith("getConfigData")
        add(key, is_data)

    for m in CONFIG_DATA_UTIL_RE.finditer(text):
        key = m.group("key1") or m.group("key2") or m.group("key3")
        if key:
            add(key, True)

    # Enchantments / attributes wrapped after getConfigStringList + ConfigDataUtil
    if "ConfigDataUtil.getEnchantmentsConfigData" in text:
        if "enchantments" in opts:
            opts["enchantments"].config_data = True
    if re.search(r"ConfigDataUtil\.get.*Attribute", text) or (
        "getAttributes" in text and "attributes" in opts
    ):
        if "attributes" in opts:
            opts["attributes"].config_data = True

    return opts


def parse_wiki_options(text: str) -> dict[str, WikiOption]:
    """Parse Configuration markdown tables for option keys + ConfigData column."""
    opts: dict[str, WikiOption] = {}
    lines = text.splitlines()
    in_configish = False
    header_cols: list[str] = []
    configdata_idx: int | None = None
    # Nested section prefix, e.g. ## Revert section (`revert`):
    section_prefix = ""

    def add_key(key: str, cd: bool | None) -> None:
        key = key.strip()
        if not key or key.lower() in {"option", "options"}:
            return
        # Skip prose-y backtick spans that aren't config keys
        if " " in key and not key.startswith(("str-", "spell-")):
            return
        full = f"{section_prefix}{key}" if section_prefix and not key.startswith(section_prefix) else key
        opts[full] = WikiOption(key=full, config_data=cd)
        # Also record bare key when prefixed (agents may look either way)
        if full != key and key not in opts:
            opts[key] = WikiOption(key=key, config_data=cd)

    for line in lines:
        heading = re.match(r"^#{1,3}\s+(?P<title>.+?)\s*$", line)
        if heading:
            title = heading.group("title")
            title_l = title.lower()
            in_configish = any(
                t in title_l
                for t in (
                    "configuration",
                    "config",
                    "options",
                    "section",
                    "format",
                )
            )
            header_cols = []
            configdata_idx = None
            # Capture `revert` from "Revert section (`revert`):"
            pref = re.search(r"`([a-z0-9_-]+)`", title_l)
            if pref and ("section" in title_l or title_l.strip().endswith(":")):
                section_prefix = pref.group(1) + "."
            elif any(t in title_l for t in ("configuration", "config options", "owned")):
                section_prefix = ""
            elif in_configish and pref and "spell" not in title_l:
                # e.g. ## `models` entries
                section_prefix = pref.group(1) + "."
            continue

        if not line.strip().startswith("|"):
            continue

        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells:
            continue

        # Header row
        if cells[0].lower() in {"option", "options", "key"} or (
            len(cells) > 1 and cells[0].lower().startswith("option")
        ):
            header_cols = [c.lower() for c in cells]
            configdata_idx = next(
                (
                    i
                    for i, c in enumerate(header_cols)
                    if "configdata" in c.replace(" ", "")
                ),
                None,
            )
            if not in_configish and cells[0].lower().startswith("option"):
                in_configish = True
            continue

        # Separator
        if cells and re.fullmatch(r":?-{3,}:?", cells[0].replace(" ", "")):
            continue

        if not in_configish and not header_cols:
            continue

        first = cells[0]
        keys = [k.strip() for k in re.findall(r"`([^`]+)`", first)]
        if not keys:
            continue

        cd: bool | None = None
        if configdata_idx is not None and configdata_idx < len(cells):
            raw = cells[configdata_idx].strip().lower().strip("*_`")
            if raw in {"yes", "true", "y"}:
                cd = True
            elif raw in {"no", "false", "n"}:
                cd = False
        else:
            last = cells[-1].strip().lower().strip("*_`")
            if last in {"yes", "true", "y"}:
                cd = True
            elif last in {"no", "false", "n"}:
                cd = False

        for key in keys:
            # Compound cells may list aliases: `radius` or `x-radius`, `y-radius`
            # Also split on commas inside a single backtick span rarely used.
            if "," in key:
                for part in key.split(","):
                    add_key(part.strip(), cd)
            else:
                add_key(key, cd)

    return opts


def is_redirect_stub(text: str) -> bool:
    # Short redirect pages
    if len(text) < 400 and REDIRECT_RE.search(text):
        return True
    if text.lstrip().lower().startswith("this page is a duplicate"):
        return True
    return False


def primary_spell_class(text: str) -> str | None:
    """First spell-class fence on the page (examples later must not claim ownership)."""
    m = SPELL_CLASS_FENCE_RE.search(text)
    return m.group("sc") if m else None


def build_wiki_indexes(
    wiki_root: Path,
) -> tuple[dict[str, Path], dict[str, list[Path]], dict[str, Path]]:
    """Return (by_filename_lower, by_primary_spell_class, by_normalized_name)."""
    by_file: dict[str, Path] = {}
    by_sc: dict[str, list[Path]] = {}
    by_norm: dict[str, Path] = {}

    def norm(s: str) -> str:
        return re.sub(r"[^a-z0-9]", "", s.lower())

    for path in wiki_root.glob("*.md"):
        by_file[path.name.lower()] = path
        # Prefer ClassName-style stems when multiple normalize equally
        n = norm(path.stem)
        prev = by_norm.get(n)
        if prev is None or (
            path.stem.endswith("Spell") and not prev.stem.endswith("Spell")
        ):
            by_norm[n] = path
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if is_redirect_stub(text):
            continue
        sc = primary_spell_class(text)
        if sc:
            by_sc.setdefault(sc, []).append(path)

    return by_file, by_sc, by_norm


def wiki_filename_candidates(class_name: str, category: str) -> list[str]:
    hy = camel_to_hyphen(class_name)
    base = class_name[:-5] if class_name.endswith("Spell") else class_name
    hy_base = camel_to_hyphen(base)
    cands = [
        f"{class_name}.md",
        f"{hy}.md",
        f"{hy_base}-Spell.md",
        f"{hy_base}-spell.md",
        f"{base}-Spell.md",
        f"{base}-spell.md",
        # FrostwalkSpell -> Frost-Walk.md style (strip Spell, re-hyphenate)
        f"{hy_base}.md",
    ]
    if category and category != "general":
        cat = category.capitalize()
        cands.extend(
            [
                f"{cat}-{hy}.md",
                f"{cat}-{class_name}.md",
                f"{cat}-{hy_base}-Spell.md",
                f"{cat}-{base}-Spell.md",
            ]
        )
    # Preserve order, drop dups
    seen: set[str] = set()
    out: list[str] = []
    for c in cands:
        cl = c.lower()
        if cl not in seen:
            seen.add(cl)
            out.append(c)
    return out


def resolve_redirect(path: Path, by_file: dict[str, Path]) -> Path | None:
    text = path.read_text(encoding="utf-8", errors="replace")
    if not is_redirect_stub(text):
        return path
    link = re.search(r"\[\[([^\]]+)\]\]", text)
    if not link:
        return None
    target = link.group(1).strip()
    for alt in (
        f"{target}.md",
        f"{target.replace(' ', '-')}.md",
        f"{target.replace(' ', '')}.md",
    ):
        alt_path = by_file.get(alt.lower())
        if alt_path is None:
            continue
        resolved = resolve_redirect(alt_path, by_file)
        if resolved is not None:
            return resolved
    return None


def pick_sc_page(spell: SpellInfo, hits: list[Path]) -> Path | None:
    if not hits:
        return None
    if len(hits) == 1:
        return hits[0]
    cat_pref = [
        p for p in hits if p.name.lower().startswith(spell.category.lower() + "-")
    ]
    if cat_pref:
        return cat_pref[0]
    # Prefer filename containing the class name
    class_pref = [
        p
        for p in hits
        if spell.class_name.lower() in re.sub(r"[^a-z0-9]", "", p.stem.lower())
        or camel_to_hyphen(spell.class_name).lower() in p.name.lower()
    ]
    if class_pref:
        return class_pref[0]
    return hits[0]


def find_wiki_page(
    spell: SpellInfo,
    by_file: dict[str, Path],
    by_sc: dict[str, list[Path]],
    by_norm: dict[str, Path],
) -> Path | None:
    # 1) Filename heuristics first (ClassName.md / Hyphen-Spell.md / Category-…)
    for cand in wiki_filename_candidates(spell.class_name, spell.category):
        hit = by_file.get(cand.lower())
        if hit is None:
            continue
        resolved = resolve_redirect(hit, by_file)
        if resolved is not None:
            return resolved

    # 2) Primary spell-class fence ownership
    sc_page = pick_sc_page(spell, by_sc.get(spell.spell_class, []))
    if sc_page is not None:
        return sc_page

    # Shared wiki pages document multiple DummySpell variants; accept sibling primary
    if spell.class_name == "DummySpell":
        for alt in (
            ".instant.DummySpell",
            ".targeted.DummySpell",
            ".buff.DummySpell",
        ):
            if alt == spell.spell_class:
                continue
            sc_page = pick_sc_page(spell, by_sc.get(alt, []))
            if sc_page is not None:
                return sc_page

    # 3) Normalized stem match (FrostwalkSpell ~= Frost-Walk)
    def norm(s: str) -> str:
        return re.sub(r"[^a-z0-9]", "", s.lower())

    for key in (
        norm(spell.class_name),
        norm(camel_to_hyphen(spell.class_name)),
        norm(spell.class_name[:-5]) if spell.class_name.endswith("Spell") else None,
    ):
        if key and key in by_norm:
            resolved = resolve_redirect(by_norm[key], by_file)
            if resolved is not None:
                # Avoid grabbing unrelated pages that only share a short stem
                rnorm = norm(resolved.stem)
                if key in rnorm or rnorm in key:
                    return resolved

    return None


def scan_spells() -> list[SpellInfo]:
    if not SPELLS_JAVA.is_dir():
        raise SystemExit(f"Spells Java tree not found: {SPELLS_JAVA}")

    by_file, by_sc, by_norm = build_wiki_indexes(WIKI_ROOT)
    spells: list[SpellInfo] = []

    for java_path in sorted(SPELLS_JAVA.rglob("*Spell.java")):
        text = java_path.read_text(encoding="utf-8", errors="replace")
        class_name = is_concrete_spell_class(text, java_path)
        if not class_name:
            continue
        category, spell_class = category_and_spell_class(java_path)
        info = SpellInfo(
            class_name=class_name,
            spell_class=spell_class,
            category=category,
            java_path=java_path,
            java_options=extract_java_options(text),
        )
        wiki_path = find_wiki_page(info, by_file, by_sc, by_norm)
        if wiki_path is not None:
            info.wiki = wiki_path.name
            wiki_text = wiki_path.read_text(encoding="utf-8", errors="replace")
            info.wiki_options = parse_wiki_options(wiki_text)
        spells.append(info)

    return spells


def build_entry(spell: SpellInfo) -> dict:
    java_keys = set(spell.java_options)
    wiki_keys = set(spell.wiki_options)
    all_keys = sorted(java_keys | wiki_keys)

    options = []
    for key in all_keys:
        j = spell.java_options.get(key)
        w = spell.wiki_options.get(key)
        if j is not None:
            config_data = j.config_data
        elif w is not None and w.config_data is not None:
            config_data = w.config_data
        else:
            config_data = False
        options.append(
            {
                "key": key,
                "configData": bool(config_data),
                "inWiki": key in wiki_keys,
            }
        )

    undocumented = spell.wiki is None
    # Java keys not documented on the wiki page
    missing = sorted(java_keys - wiki_keys) if not undocumented else sorted(java_keys)
    # Alias: options that exist only on the Java side
    java_only = sorted(java_keys - wiki_keys)

    return {
        "class": spell.class_name,
        "spellClass": spell.spell_class,
        "wiki": spell.wiki,
        "category": spell.category,
        "options": options,
        "wikiMissingOptions": missing,
        "javaOnlyOptions": java_only,
        "undocumented": undocumented,
    }


def main() -> int:
    spells = scan_spells()
    entries = [build_entry(s) for s in spells]
    payload = {
        "generated": date.today().isoformat(),
        "spells": entries,
    }
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    undocumented = sum(1 for e in entries if e["undocumented"])
    with_missing = sum(1 for e in entries if e["wikiMissingOptions"])
    print(
        f"Wrote {OUT_PATH.relative_to(WORKSPACE_ROOT)}: "
        f"{len(entries)} spells, {undocumented} undocumented, "
        f"{with_missing} with wikiMissingOptions"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
