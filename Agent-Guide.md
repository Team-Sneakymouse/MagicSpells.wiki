# Agent Guide

Entrypoint for choosing and writing MagicSpells YAML on this fork. Humans can use it too; the layout is meant for agents that should load little context until a type is chosen.

## How to pick a spell

1. Skim the **Task → spell** table below, or open [[Spell List]] and pick by one-liner.
2. Open only the matching spell page for owned options (see **ConfigData** column) and a minimal YAML example.
3. Pull shared docs only as needed:
   - [[Spell Configuration]] — base keys every spell shares
   - [[Spell chaining]] — main vs sub-spells, `helper-spell`, cast modes
   - [[Cast arguments]] — `mode=`, `power=`, delays on sub-spell strings
   - [[Modifiers]] / [[Modifier Condition List]] — conditions on cast / targets
   - [[Spell Effects]] — particles, sounds, titles under `effects:`
   - [[Variables]] — types, `variable-mods-*`, expressions
   - [[Magic Items]] / [[Cast Items]] — item definitions and cast triggers
   - [[Spell Filter]] — allow/deny spells and tags (config or string form)
   - [[Entity Data]] — spawned/disguised entity options and per-type matrix
   - [[Passive Trigger List]] — skim registered passive `triggers:` names
4. Before inventing a novel structure, check [[Spell Cookbook]] and [[Spell Anti-Patterns]].
5. Page shape and deprecation banners: [[Wiki Conventions]].

Do not invent a new `spell-class` when an existing [[Spell List]] entry already matches the job.

## Task → spell

| I need to… | Reach for | `spell-class` |
|---|---|---|
| Glue: messages, variables, effects-only | [[Dummy Spell]] | `.instant.DummySpell` / `.targeted.DummySpell` / `.buff.DummySpell` |
| Run several helpers in order | [[Multi Spell]] | `.MultiSpell` |
| Same, but keep entity/location target | [[Targeted Multi Spell]] | `.TargetedMultiSpell` |
| React to an event (join, click, damage, …) | [[Passive Spell]] | `.PassiveSpell` |
| Deal instant damage | [[Pain Spell]] | `.targeted.PainSpell` |
| Apply potion effect(s) | [[Potion Effect Spell]] | `.targeted.PotionEffectSpell` |
| Hit everyone in a radius with helpers | [[Area Effect Spell]] | `.targeted.AreaEffectSpell` |
| Give / drop items | [[Conjure Spell]] | `.instant.ConjureSpell` |
| Run a Bukkit/console command | [[External Command Spell]] | `.ExternalCommandSpell` |
| Open a GUI that casts spells | [[Menu Spell]] | `.MenuSpell` |
| Fire a particle projectile | [[Particle Projectile Spell]] | `.instant.ParticleProjectileSpell` |
| Throw an item as a projectile | [[Item Projectile Spell]] | `.instant.ItemProjectileSpell` |
| Place a ticking block helper | [[Pulser Spell]] | `.targeted.PulserSpell` |
| Repeat casts for a duration | [[Loop Spell]] | `.targeted.LoopSpell` |
| Armor-stand pulse totem | [[Totem Spell]] | `.targeted.TotemSpell` |
| Temporary / permanent block replace | [[Replace Spell]] | `.targeted.ReplaceSpell` |
| Undo temporary block changes | [[Undo Spell]] | `.targeted.UndoSpell` |
| Scan blocks and cast on matches | [[Area Scan Spell]] | `.targeted.AreaScanSpell` |
| Buff: speed / flight / armor / … | [[Spell List]] buff section | `.buff.*` |
| Learn / bind / list spells (commands) | [[Spell List]] command section | `.command.*` |

## Composition defaults

These types dominate real configs:

| Reach for | `spell-class` | When |
|---|---|---|
| **Dummy** | `.instant.DummySpell`, `.targeted.DummySpell`, `.buff.DummySpell` | Glue: messages, `variable-mods-*`, effects-only |
| **Multi** | `.MultiSpell` | Cast several helpers (or randomly one) |
| **Targeted Multi** | `.TargetedMultiSpell` | Multi that keeps the original target |
| **Passive** | `.PassiveSpell` | Event entrypoint (`triggers:`); not a normal sub-spell |
| **Conjure** | `.instant.ConjureSpell` | Inventory / bag / ender chest / drops |
| **External Command** | `.ExternalCommandSpell` | Bridge to other plugins |
| **Area Effect** | `.targeted.AreaEffectSpell` | Helpers on entities in a radius |
| **Menu** | `.MenuSpell` | GUI slots cast other spells |

Typical chain: **Passive or cast-item main** → **Multi / Targeted Multi** → **Dummy / Conjure / damage / command helpers** (`helper-spell: true` on the helpers).

## Authoring checklist

- Sub-spells only fired by others: `helper-spell: true` ([[Spell chaining]]).
- Mains need grant/teach / `always-granted` / `permission-name`; helpers should not generate permissions.
- Sub-spells default to `partial` cast mode; use `(mode=full)` when you need cooldown, cost, or `str-*` messages.
- Prefer an existing similar spell page before copying unusual option names.
- In this workspace, test with `./gradlew runServer` and `MagicSpells/core/run/plugins/MagicSpells/spells-test.yml`. Reload: `/ms reload`.

## Machine indexes

Generated inventory for agents (do not hand-edit):

| File | Contents |
|---|---|
| [`spell-index.json`](spell-index.json) | `spell-class` → wiki page → owned options / ConfigData; top-level `coverage` |
| [`effect-index.json`](effect-index.json) | effect name → Java class → wiki / owned options |
| [`modifier-condition-index.json`](modifier-condition-index.json) | condition name → Java class → `inWikiDetail` / one-liner |
| [`passive-trigger-index.json`](passive-trigger-index.json) | Passive `triggers:` name → Java listener → one-liner |
| [`configdata-coverage.md`](configdata-coverage.md) | short ConfigData coverage table (from spell index) |
| [`configdata-backlog.md`](configdata-backlog.md) | priority spells still heavy on static (`ConfigData: no`) keys |

Regenerate from the workspace root:

```bash
python3 scripts/wiki/generate-all.py
```

Thin wrappers under `MagicSpells.wiki/scripts/` still call the same generators.

## After code changes

Update this wiki in the same task: feature page, [[Spell List]] one-liner (or [[Spell Effects]] / [[Modifier Condition List]] entry), ConfigData column accurate to Java. Follow [[Wiki Conventions]].
