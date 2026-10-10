#!/usr/bin/env python3
"""CI helper: fail if spell-index.json has undocumented spells or wiki gaps.

Usage:
  python3 MagicSpells.wiki/scripts/check-spell-index.py
  python3 MagicSpells.wiki/scripts/check-spell-index.py --regenerate

Exits 0 when clean, 1 when problems are found, 2 on usage/IO errors.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
WIKI_ROOT = SCRIPT_DIR.parent
INDEX_PATH = WIKI_ROOT / "spell-index.json"
GENERATE = SCRIPT_DIR / "generate-spell-index.py"


def load_index(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit(f"Missing {path}; run generate-spell-index.py first") from None
    except json.JSONDecodeError as e:
        raise SystemExit(f"Invalid JSON in {path}: {e}") from e


def report(index: dict) -> tuple[list[str], list[str]]:
    undocumented: list[str] = []
    missing_opts: list[str] = []
    for spell in index.get("spells", []):
        sc = spell.get("spellClass", spell.get("class", "?"))
        if spell.get("undocumented"):
            undocumented.append(sc)
        gaps = spell.get("wikiMissingOptions") or []
        if gaps:
            missing_opts.append(f"{sc}: {', '.join(gaps)}")
    return undocumented, missing_opts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--regenerate",
        action="store_true",
        help="Run generate-spell-index.py before checking",
    )
    parser.add_argument(
        "--allow-missing-options",
        action="store_true",
        help="Only fail on undocumented=true (ignore wikiMissingOptions)",
    )
    args = parser.parse_args()

    if args.regenerate:
        proc = subprocess.run([sys.executable, str(GENERATE)], check=False)
        if proc.returncode != 0:
            return 2

    index = load_index(INDEX_PATH)
    undocumented, missing_opts = report(index)

    print(f"spell-index.json generated={index.get('generated')} spells={len(index.get('spells', []))}")
    print(f"undocumented: {len(undocumented)}")
    for sc in undocumented:
        print(f"  - {sc}")
    print(f"wikiMissingOptions: {len(missing_opts)}")
    for line in missing_opts:
        print(f"  - {line}")

    fail = bool(undocumented)
    if not args.allow_missing_options and missing_opts:
        fail = True

    if fail:
        print("FAIL: spell inventory has documentation gaps")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
