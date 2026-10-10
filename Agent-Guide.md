# Agent Guide

Entrypoint for choosing and writing MagicSpells YAML on this fork. Humans can use it too; the layout is meant for agents that should load little context until a spell type is chosen.

## How to pick a spell

1. Open [[Spell List]] and skim the one-liners for intent (glue, damage, items, menus, movement, world edit, etc.).
2. Open only the matching spell page for options, defaults, and a minimal YAML example.
3. Pull shared options only as needed:
   - [[Spell Configuration]] — base keys every spell shares
   - [[Spell chaining]] — main vs sub-spells, `helper-spell`, cast modes
   - [[Cast arguments]] — `mode=`, `power=`, delays on sub-spell strings
   - [[Modifiers]] — conditions on cast / targets
   - [[Spell Effects]] — particles, sounds, titles under `effects:`
   - [[Variables]] — `variable-mods-*`, expressions
   - [[Magic Items]] / [[Cast Items]] — item definitions and cast triggers

Do not invent a new `spell-class` when an existing list entry already matches the job.

## Composition defaults

These types dominate real configs. Reach for them first:

| Reach for | `spell-class` | When |
|---|---|---|
| **Dummy** | `.instant.DummySpell`, `.targeted.DummySpell`, `.buff.DummySpell` | Glue: messages, `variable-mods-*`, effects-only, no world change |
| **Multi** | `.MultiSpell` | Cast several helpers in sequence (or randomly one) from one entry |
| **Targeted Multi** | `.TargetedMultiSpell` | Same as Multi, but keep the original entity/location target across helpers |
| **Passive** | `.PassiveSpell` | Event entrypoint (`triggers:`); cannot be cast as a normal sub-spell |
| **Conjure** | `.instant.ConjureSpell` | Give or drop items (inventory, bag, ender chest, world) |
| **External Command** | `.ExternalCommandSpell` | Run Bukkit/console commands (bridges to other plugins) |
| **Area Effect** | `.targeted.AreaEffectSpell` | Apply listed spells to entities in a radius |
| **Menu** | `.MenuSpell` | Open a GUI that casts other spells |

Typical chain shape: **Passive or cast-item main** → **Multi / Targeted Multi** → **Dummy / Conjure / damage / command helpers** (`helper-spell: true` on the helpers).

## Authoring checklist

- Sub-spells that are only fired by other spells: set `helper-spell: true` (see [[Spell chaining]]).
- Main spells need grant/teach/`always-granted` / `permission-name`; helpers should not generate permissions.
- Sub-spells cast in `partial` mode by default; use `(mode=full)` on a sub-spell string when you need cooldown, cost, or `str-*` messages.
- Prefer reading an existing similar spell page before copying unusual option names.
- In this workspace, test on `./gradlew runServer` with `MagicSpells/core/run/plugins/MagicSpells/spells-test.yml` (or a new `spells-*.yml` there). Reload with `/ms reload`.

## After code changes

If you add or change a spell/effect/config surface in `MagicSpells/`, update this wiki in the same task: feature page, [[Spell List]] one-liner (or [[Spell Effects]] entry), defaults matching Java.
