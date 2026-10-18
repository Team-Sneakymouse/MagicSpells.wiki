[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/MinionSpell.java)

```yml
spell-class: ".buff.MinionSpell"
```

# Targeting:
This spell can only be cast by/on players.

# Description
A buff spell that summons a minion bound to the player.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the minion changes targets or deals damage.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `mob-chances` | A list of possible minion types with chance. Format: `<EntityType> <chance>`. If empty/omitted, defaults to `Zombie 100`. | `[Zombie 100]` | no |
| `potion-effects` | A list of potion effects to apply to the summoned minion. Format: `<type> [duration] [strength] [ambient]`. | null | no |
| `attributes` | [Attribute list](Other-Data-Types#attributes) to apply to the summoned minion. Expression-capable via ConfigData. | null | yes |
| `main-hand` | The item to be held in the minion's main hand. | `""` | no |
| `off-hand` | The item to be held in the minion's off-hand. | `""` | no |
| `helmet` | The armor piece to show up in the helmet slot. | `""` | no |
| `chestplate` | The armor piece to show up in the chestplate slot. | `""` | no |
| `leggings` | The armor piece to show up in the leggings slot. | `""` | no |
| `boots` | The armor piece to show up in the boots slot. | `""` | no |
| `minion-targets` | [Target list](Valid-Target-List#list-based) for what the minion may attack. | null | no |
| `main-hand-drop-chance` | Chance (0–100) to drop the main-hand item. | 0 | no |
| `off-hand-drop-chance` | Chance (0–100) to drop the off-hand item. | 0 | no |
| `helmet-drop-chance` | Chance (0–100) to drop the helmet. | 0 | no |
| `chestplate-drop-chance` | Chance (0–100) to drop the chestplate. | 0 | no |
| `leggings-drop-chance` | Chance (0–100) to drop the leggings. | 0 | no |
| `boots-drop-chance` | Chance (0–100) to drop the boots. | 0 | no |
| `spell-on-spawn` | [Sub-spell](Spell-chaining#sub-spells) cast when the minion spawns (caster casts at the minion/location). | `""` | no |
| `spell-on-attack` | [Sub-spell](Spell-chaining#sub-spells) cast when the minion lands a hit (caster casts at the target). | `""` | no |
| `spell-on-death` | [Sub-spell](Spell-chaining#sub-spells) cast when the minion dies (caster casts at the location). | `""` | no |
| `spawn-offset` | Spawn offset vector as `x,y,z`. | `1,0,0` | no |
| `follow-range` | Distance the minion should try to stay from the caster. | 1.5 | no |
| `follow-speed` | Speed at which the minion runs to the caster when too far. | 1 | no |
| `max-distance` | Maximum distance from the caster before the minion runs back. | 30 | no |
| `power-affects-health` | Whether spell power influences health. | false | yes |
| `power-health-factor` | Factor used when applying spell power to health. | 1 | yes |
| `max-health` | Maximum health the minion can have. | 20 | yes |
| `health` | Starting health of the minion on spawn. | 20 | yes |
| `minion-name` | Display name of the minion. If set, the nameplate always shows. | `""` | no |
| `gravity` | Whether the minion should follow gravity. | true | no |
| `baby` | Whether the minion should be a baby version of the mob. | false | no |
| `prevent-sun-burn` | Whether to prevent the minion from taking sun burn damage. | true | no |

# Example:
```yaml
HellKnight:
    spell-class: ".buff.MinionSpell"
    permission-name: necromancer
    duration: 60
    mob-chances:
        - Wither_Skeleton 100
    minion-name: "&a%c's &cHell Knight"
    prevent-sun-burn: true
    follow-range: 25
    follow-speed: 1
    spell-on-spawn: MinionSpawnEffect
    max-health: 40
    health: 40
    max-distance: 25
    main-hand: stone_axe
    off-hand: shield
    helmet: diamond_helmet#000000;durability--100|&0Sacrificial__Helmet
    chestplate: diamond_chestplate#000000;durability--100|&0Sacrificial__Plate
    leggings: diamond_leggings#000000;durability--100|&0Sacrificial__Leggings
    boots: diamond_boots#000000;durability--100|&0Sacrificial__Boots
    toggle: false
    minion-targets:
        - players
        - nonplayers
    attributes:
        - "knockback_resistance 5 addnumber"
        - "armor 4 addnumber"
    potion-effects:
        - 2 1200 1
MinionSpawnEffect:
    spell-class: ".targeted.DummySpell"
    helper-spell: true
    permission-name: necromancer
    effects:
           1:
            position: target
            effect: effectlib
            effectlib:
                class: AnimatedBallEffect
                particle: EXPLOSION_LARGE
                particles: 10
                particlesPerIteration: 10
                size: 1
                yOffset: 1
                xFactor: 1
                yFactor: 1.25
                zFactor: 1
                period: 0
                iterations: 1
                visibleRange: 100
           2:
            position: target
            effect: lightning
```
