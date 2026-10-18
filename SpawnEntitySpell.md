[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/SpawnEntitySpell.java)

```yml
spell-class: ".targeted.SpawnEntitySpell"
```

# Description
Targeted Spell. Spawns an entity at the targeted location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `entity` | [[Entity Data]] config section. | null | no |
| `entity-type` | Legacy flat alternative to `entity.entity` when `entity` is omitted. Common Entity Data scalars on the spell root (`tamed`, `baby`, `color`, …) are copied into a synthetic section. Prefer `entity:`. | "" | no |
| `main-hand` | Item in the main hand. | "" | no |
| `off-hand` | Item in the off-hand. | "" | no |
| `helmet` | Helmet item. | "" | no |
| `chestplate` | Chestplate item. | "" | no |
| `leggings` | Leggings item. | "" | no |
| `boots` | Boots item. | "" | no |
| `main-hand-drop-chance` | Chance of dropping the main-hand item (0–100 style drop chance). | 0 | yes |
| `off-hand-drop-chance` | Chance of dropping the off-hand item. | 0 | yes |
| `helmet-drop-chance` | Chance of dropping the helmet. | 0 | yes |
| `chestplate-drop-chance` | Chance of dropping the chestplate. | 0 | yes |
| `leggings-drop-chance` | Chance of dropping the leggings. | 0 | yes |
| `boots-drop-chance` | Chance of dropping the boots. | 0 | yes |
| `y-offset` | Modifies the mob's spawn height. | 0.1 | yes |
| `duration` | Duration of the mob (in ticks). `0` means permanent until removed otherwise. | 0 | yes |
| `fire-ticks` | Amount of fire ticks applied to the mob. | 0 | yes |
| `target-interval` | Interval between targeting attempts (in ticks). `-1` disables interval targeting. | -1 | yes |
| `spell-interval` | Interval in ticks for the `interval-spell` to be cast. | 20 | no |
| `target-priority-limit` | If a priority target was found, ignore them if they are already being targeted by at least this many mobs from this spell. | 5 | yes |
| `target-range` | Target range. | 20 | yes |
| `target-priority-range` | If a valid target is found within this radius, attack the closest target instead of a random one. | 10 | yes |
| `retarget-range` | Retarget range. | 50 | yes |
| `toggle` | Whether every second cast should remove the entities from the last cast instead. | false | yes |
| `location` | Location where the mob should be spawned (`focus`, `target`, `caster`, `random`, `casteroffset:y`). `random` spawns in a radius determined by spell power. | target | no |
| `nameplate-text` | Name above the mob. | null | no |
| `no-ai` | Should the mob spawn with no AI? | false | no |
| `gravity` | Should the mob use gravity? | true | no |
| `set-owner` | If the entity is tameable, the caster will be its owner. | false | no |
| `remove-ai` | Should the mob's AI goals be cleared on spawn? | false | no |
| `remove-mob` | Whether to clean up spell-managed mob state when it dies. | true | no |
| `invulnerable` | Whether the spawned entity is invulnerable. | false | no |
| `use-caster-name` | Should the mob use the caster's name? | false | no |
| `add-look-at-player-ai` | Should the mob look at players (when `remove-ai` is true)? | false | no |
| `allow-spawn-in-midair` | Can the mob spawn in midair? | false | no |
| `cancel-attack` | Whether to cancel the entity's vanilla attack damage events while still allowing `attack-spell` handling. | true | no |
| `synchronise-interval-spells` | If `true`, all entities spawned by this spell cast their `interval-spell` at the same time. | false | no |
| `attack-spell` | [Sub-spell](Spell-chaining#sub-spells) cast when the mob attacks. | "" | no |
| `spell-on-spawn` | [Sub-spell](Spell-chaining#sub-spells) cast when the mob spawns. | "" | no |
| `spell-on-death` | [Sub-spell](Spell-chaining#sub-spells) cast when the mob dies. | "" | no |
| `interval-spell` | [Sub-spell](Spell-chaining#sub-spells) cast by the mob on `spell-interval`. | "" | no |
| `attributes` | [Attribute list](Other-Data-Types#attributes) for the mob. Values support ConfigData expressions. | null | yes |
| `potion-effects` | Potion effect list for the mob (`type [duration] [amplifier] [ambient] [hidden]`). | null | no |
| `mounts` | Map of unique mount section names. Each subsection is an [[Entity Data]] definition stacked under the spawned entity. | null | no |
| `remove-mounts-if-any-die` | If true, when any entity in the mount stack dies, the whole mount stack is removed. | true | no |

# Example:

```yaml
Summon-Wolf:
    spell-class: ".targeted.SpawnEntitySpell"
    name: Summon-Wolf
    cooldown: 60
    location: caster
    entity:
        entity: wolf
        tamed: true
        color: blue
```
