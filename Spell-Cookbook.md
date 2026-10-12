> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Spell Cookbook

Short, anonymized YAML recipes for common chains. Fake names only (`main`, `helper_fx`, …). For mistakes to avoid, see [[Spell Anti-Patterns]]. Entrypoint: [[Agent Guide]]. Spell one-liners: [[Spell List]].

Each recipe lists **When to use**, minimal YAML, and **spell-classes**.

### Pattern frequency (anonymized)

Approximate shares from a large private config corpus (~13k spell definitions across hundreds of YAML files). Heuristic chain shapes resolve child names to `spell-class` when present in the same corpus; counts are approximate. No internal spell names.

| Pattern | Approx share / note |
|---|---|
| `.instant.DummySpell` defs | ~30% of all spell-class entries |
| Any `DummySpell` (instant/targeted/buff) | ~34% of defs — dominant leaf helper |
| `.MultiSpell` defs | ~18% of defs |
| `.instant.ConjureSpell` defs | ~11% of defs |
| `.ExternalCommandSpell` defs | ~8% of defs |
| `.PassiveSpell` defs | ~6% of defs |
| Passive → Multi (in `spells:`) | ~28% of Passives that list spells |
| Passive → Dummy* | ~39% of Passives that list spells |
| Multi → Dummy* | ~52% of Multis that list spells; ~34% are Dummy*-only among resolved children |
| Multi → nested Multi | ~35% of Multis that list spells |
| `.TargetedMultiSpell` defs | ~2% of defs (far less common than Multi) |

_Regenerate: `python3 scripts/wiki/mine-pattern-frequency.py <corpus-root>` (from workspace root)._

---

## 1. Passive trigger → Multi → Dummy

**When to use:** Event entrypoint that runs effects and a variable change together.

**spell-classes:** `.PassiveSpell`, `.MultiSpell`, `.instant.DummySpell`

```yaml
main:
    spell-class: ".PassiveSpell"
    always-granted: true
    triggers:
        - takedamage
    spells:
        - helper_chain

helper_chain:
    spell-class: ".MultiSpell"
    helper-spell: true
    spells:
        - helper_fx
        - helper_var

helper_fx:
    spell-class: ".instant.DummySpell"
    helper-spell: true
    effects:
        spark:
            position: caster
            effect: particles
            particle-name: spark
            count: 8

helper_var:
    spell-class: ".instant.DummySpell"
    helper-spell: true
    variable-mods-cast:
        - my_counter +1
```

---

## 2. Passive join → Cleanse / reset helpers

**When to use:** On login, clear leftover buffs or status before play continues.

**spell-classes:** `.PassiveSpell`, `.MultiSpell`, `.targeted.CleanseSpell`, `.instant.DummySpell`

```yaml
main:
    spell-class: ".PassiveSpell"
    always-granted: true
    triggers:
        - join
    spells:
        - helper_chain

helper_chain:
    spell-class: ".MultiSpell"
    helper-spell: true
    spells:
        - helper_cleanse
        - helper_reset

helper_cleanse:
    spell-class: ".targeted.CleanseSpell"
    helper-spell: true
    target-self: true
    remove:
        - buff:*
        - poison

helper_reset:
    spell-class: ".instant.DummySpell"
    helper-spell: true
    variable-mods-cast:
        - session_flag =0
```

---

## 3. Menu slot → Conjure item

**When to use:** GUI option that gives the player a simple item.

**spell-classes:** `.MenuSpell`, `.instant.ConjureSpell`

```yaml
main:
    spell-class: ".MenuSpell"
    always-granted: true
    title: "Pick one"
    min-rows: 1
    options:
        give_stone:
            slot: 4
            item: stone
            spell: helper_conjure

helper_conjure:
    spell-class: ".instant.ConjureSpell"
    helper-spell: true
    add-to-inventory: true
    items:
        - stone 1
```

---

## 4. AreaEffect → Pain or PotionEffect

**When to use:** Hit nearby entities with damage or a status effect.

**spell-classes:** `.targeted.AreaEffectSpell`, `.targeted.PainSpell`, `.targeted.PotionEffectSpell`

```yaml
main:
    spell-class: ".targeted.AreaEffectSpell"
    always-granted: true
    point-blank: true
    horizontal-radius: 4
    vertical-radius: 3
    can-target: players,nonplayers
    spells:
        - helper_dmg
        - helper_slow

helper_dmg:
    spell-class: ".targeted.PainSpell"
    helper-spell: true
    damage: 2

helper_slow:
    spell-class: ".targeted.PotionEffectSpell"
    helper-spell: true
    targeted: true
    type: slowness
    duration: 40
    strength: 0
```

---

## 5. ExternalCommand console bridge

**When to use:** Run a server/console command from a spell (plugin bridges).

**spell-classes:** `.ExternalCommandSpell`

```yaml
main:
    spell-class: ".ExternalCommandSpell"
    always-granted: true
    execute-on-console-instead: true
    command-to-execute:
        - "say hello %a"
```

`%a` is the caster name. More parameters: [[External Command Spell]].

---

## 6. Projectile with spell-on-hit

**When to use:** Fire a projectile that applies a helper on entity (or ground) hit.

**spell-classes:** `.instant.ParticleProjectileSpell` (or `.instant.ItemProjectileSpell`), `.targeted.PainSpell`

```yaml
main:
    spell-class: ".instant.ParticleProjectileSpell"
    always-granted: true
    projectile-velocity: 12
    hit-players: true
    hit-non-players: true
    spell-on-hit-entity: helper_dmg

helper_dmg:
    spell-class: ".targeted.PainSpell"
    helper-spell: true
    damage: 3
```

For item projectiles, use `.instant.ItemProjectileSpell` with the same `spell-on-hit-entity` / `spell-on-hit-ground` pattern.

---

## 7. Loop or Pulser ticking helper

**When to use:** Repeat a helper on an interval (timed aura tick or placed pulse block).

**spell-classes:** `.targeted.LoopSpell` + `.instant.DummySpell`, or `.targeted.PulserSpell` + helper

```yaml
main:
    spell-class: ".targeted.LoopSpell"
    always-granted: true
    targeted: false
    interval: 20
    iterations: 5
    spells:
        - helper_fx

helper_fx:
    spell-class: ".instant.DummySpell"
    helper-spell: true
    effects:
        puff:
            position: caster
            effect: particles
            particle-name: cloud
            count: 4
```

Pulser variant (block at target that ticks `spells:`):

```yaml
main:
    spell-class: ".targeted.PulserSpell"
    always-granted: true
    block-type: stone
    interval: 20
    total-pulses: 5
    spells:
        - helper_fx

helper_fx:
    spell-class: ".instant.DummySpell"
    helper-spell: true
```

---

## 8. TargetedMulti preserving target

**When to use:** One targeted cast must run Dummy (vars/effects) and Pain on the **same** target.

**spell-classes:** `.TargetedMultiSpell`, `.targeted.DummySpell`, `.targeted.PainSpell`

```yaml
main:
    spell-class: ".TargetedMultiSpell"
    always-granted: true
    spells:
        - helper_fx
        - helper_dmg

helper_fx:
    spell-class: ".targeted.DummySpell"
    helper-spell: true
    require-entity-target: true
    variable-mods-cast:
        - hit_count +1
    effects:
        hit:
            position: target
            effect: particles
            particle-name: crit
            count: 6

helper_dmg:
    spell-class: ".targeted.PainSpell"
    helper-spell: true
    damage: 4
```

Using plain `.MultiSpell` here often drops the entity target for later helpers — see [[Spell Anti-Patterns]].

---

## 9. Spawn tagged entity, then remove by tag

**When to use:** Spawn a temporary non-living entity with a scoreboard tag, then clean it up with [Remove Entity Spell](RemoveEntitySpell) (or filter with `hasscoreboardtag`).

**spell-classes:** `.targeted.SpawnEntitySpell`, `.targeted.RemoveEntitySpell`

```yaml
spawn_marker:
    spell-class: ".targeted.SpawnEntitySpell"
    entity:
        entity: armor_stand
        marker: true
        visible: false
        scoreboard-tags:
            - ms_temp_marker

remove_marker:
    spell-class: ".targeted.RemoveEntitySpell"
    can-target: armor_stand,nonliving
    range: 8
    target-modifiers:
        - hasscoreboardtag ms_temp_marker
```
