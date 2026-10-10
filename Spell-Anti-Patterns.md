> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Spell Anti-Patterns

Common YAML mistakes and the preferred fix. Prefer this page with [[Spell Cookbook]] recipes and [[Agent Guide]] when composing chains. See also [[Spell chaining]], [[Cast arguments]], and [[Spell List]].

## Mark helpers as helpers

**Prefer:** set `helper-spell: true` on every sub-spell that only exists to be cast by another spell.

Helpers skip permission generation (`grant` / `learn` / `cast` / `teach` / `tempgrant`), which keeps load time down and matches how mains grant access. Details: [[Spell chaining#helper-spells]].

```yaml
helper_fx:
    spell-class: ".instant.DummySpell"
    helper-spell: true
```

## Keep PassiveSpell as an entrypoint

**Prefer:** use `.PassiveSpell` only as a main (triggers fire it). From there, cast Multi / Dummy / other helpers.

Passive spells are not normal sub-spells. Listing a Passive inside `spells:` on a Multi (or similar) does not give a reliable “cast this passive” chain. Wire the event on the Passive; put the work in helpers.

## Preserve targets with TargetedMultiSpell

**Prefer:** `.TargetedMultiSpell` when helpers must keep the same entity or location target.

Plain `.MultiSpell` is fine for caster-centric sequences (messages, variables, conjure-to-self). When the chain starts from a targeted cast and later helpers need that target (Pain, Cleanse, targeted Dummy), use Targeted Multi. See [[TargetedMultiSpell]] and [[MultiSpell]].

## Respect ConfigData: no

**Prefer:** expressions and dynamic ConfigData only on keys marked **ConfigData yes** on the spell page.

Keys marked **ConfigData no** take a static value at load. Putting an expression there will not behave like [[Expression]] / ConfigData elsewhere. Check the Configuration table on the spell page before assuming a key is dynamic.

## Put shared options on the spell that casts

**Prefer:** put cooldown, cost, `str-*`, modifiers, effects, and grant options on the **main** (or the helper that actually runs them in `mode=full`).

Shared base options on a helper that is only ever cast in default `partial` mode do not drive the player-facing cast the way mains do. If the main ignores a message or cooldown you set only on a helper, move it (or cast that helper with `(mode=full)`). Shared keys: [[Spell Configuration]].

## Grant mains intentionally

**Prefer:** give every player-facing main a clear grant path: `always-granted: true`, and/or `permission-name`, plus teach/grant as your server uses.

Helpers should not generate permissions. Mains that lack grant configuration are easy to leave uncastable after reload. See [[Spell chaining#main-spells]] and [[Permissions]].

## Keep internal names unique across files

**Prefer:** one internal spell key per name across all loaded `spells*.yml` / `spells-*.yml` files.

Duplicate top-level keys collide at load; the last definition wins or causes confusing overrides. Prefix by feature (`main`, `helper_fx`, …) and avoid copying the same key into another file.

## Prefer UndoSpell for temporary-block undo

**Prefer:** [[UndoSpell]] (`.targeted.UndoSpell`) for undoing temporary altered blocks.

`.targeted.UndoDestroySpell` was removed on this fork. See [[UndoDestroySpell]] for the deprecation note and last source revision.

## Match cast mode to messages and costs

**Prefer:** leave sub-spells in default `partial` mode unless you need cooldown, cost, XP, cast-time display, or `str-*` messages — then use `(mode=full)` on that sub-spell string.

| Mode | Typical use |
|---|---|
| `partial` (default for sub-spells) | Silent helpers: damage, variables, effects without paying cost again |
| `full` | Player-facing feedback, cooldowns, reagents on that step |

Example: `helper_msg(mode=full)`. Full list: [[Cast arguments#mode]].

## Quick checklist

1. Helpers → `helper-spell: true`
2. Passive → entrypoint only; work in helpers
3. Need the same target across helpers → Targeted Multi
4. ConfigData column matches how you write the value
5. Shared options live where the cast mode can apply them
6. Mains have grant / `permission-name` / `always-granted` as intended
7. No duplicate internal names across files
8. Undo temporary blocks with UndoSpell, not UndoDestroySpell
9. Messages / cooldowns / costs on sub-spells need `mode=full`
