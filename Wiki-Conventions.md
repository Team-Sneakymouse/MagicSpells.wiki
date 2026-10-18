# Wiki Conventions

How feature pages on this fork wiki should look. Agents and humans: follow this when adding or editing spell, effect, or config docs. Live site: https://github.com/Team-Sneakymouse/MagicSpells/wiki

## Canonical page naming

- Prefer **`Title-With-Hyphens`** for prose topics (`Spell-Anti-Patterns`, `Spell-chaining`, `Agent-Guide`).
- Prefer **`ClassName`** when the page is one Java type (`ConjureSpell`, `TargetedMultiSpell`, `DummySpell`).
- Match nearby siblings in the same category; do not invent a third style for the same kind of page.
- If a duplicate title already exists under another casing/hyphenation, keep one canonical page and add a short redirect stub (or GitHub wiki redirect) that links to it.

GitHub wiki URLs use spaces as hyphens in page names; link with `[[Page Title]]` using the display title users expect.

## Page shape (spell / effect feature pages)

Mirror strong examples such as [[ConjureSpell]] or [[DummySpell]]:

1. **Source (main)** — link to this fork’s Java on the `main` branch, e.g.  
   `https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/.../YourSpell.java`
2. **spell-class fence** — fenced YAML with the exact `spell-class` (or effect `effect:` name).
3. **Description** — short intent paragraph.
4. **Shared-options callout** — use the text below (buff types also mention Buff Spell).
5. **Configuration** — table of options **this type owns**, with a **ConfigData** column when peers use one. Defaults and key names must match Java/YAML.
6. **Example** — at least one minimal YAML block.

Document only owned options; link shared bases instead of copying every `cooldown` / `cost` / `effects` key.

### Shared options callout

```markdown
> **Shared options:** [[Spell Configuration]] (buffs also: [[Buff Spell]]). This page lists only options this type owns.
```

## Deprecation banner

When a class, option, or page is deprecated or removed, put this near the top of the Description (or immediately under the spell-class fence):

```markdown
> **Deprecated / removed:** … Prefer [[Replacement]]. Last source: <commit link>.
```

- Name what was removed and why in one short clause.
- Link the preferred replacement page.
- Point `Last source:` at a blob or commit URL for the last revision that still contained the type (not necessarily `main` HEAD).

Example shape:

```markdown
> **Deprecated / removed:** `UndoDestroySpell` was removed (DestroySpell duration rework). Prefer [[UndoSpell]]. Last source: [3cf9fa6](https://github.com/Team-Sneakymouse/MagicSpells/blob/3cf9fa6032e1aa1895a3edb671e7287d9ed95e13/core/src/main/java/com/nisovin/magicspells/spells/targeted/UndoDestroySpell.java).
```

## Indexes and sidebar

- New spells → [[Spell List]] (correct category).
- New effects → [[Spell Effects]].
- Global YAML → [[General Configuration]], [[Mana Configuration]], [[Modifiers]], etc.
- Update [[_Sidebar]] only when adding a **top-level** doc category, not for every spell page.

### Machine indexes

After adding or changing spells, effects, or modifier conditions, regenerate the inventory files (see [[Agent Guide]]):

- `spell-index.json`, `effect-index.json`, `modifier-condition-index.json`, `configdata-coverage.md`
- Command (workspace root): `python3 scripts/wiki/generate-all.py`

## Lint

Spell feature page shape (from workspace root):

```bash
python3 scripts/wiki/check-page-shape.py --ci
```

**CI policy (gradual):** failures for missing `spell-class` fence, **Shared options** callout, or **ConfigData** column on an options table. Warnings only (do not fail CI): missing example, source link, or Description heading. Use `--strict` locally when promoting warnings.

Regenerate machine indexes:

```bash
python3 scripts/wiki/generate-all.py
```

ConfigData improvement candidates: [[configdata-backlog]] (from `report-configdata-backlog.py`).

## Related

- [[Agent Guide]] — how to pick types and write YAML
- [[Spell Cookbook]] — anonymized recipes
- [[Spell Anti-Patterns]] — common mistakes and fixes
