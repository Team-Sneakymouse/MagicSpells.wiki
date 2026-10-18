[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ChainSpell.java)

```yml
spell-class: ".targeted.ChainSpell"
```

# Description
A targeted spell that will bounce from target to target.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `bounces` | Number of times this spell should bounce. | `3` | yes |
| `interval` | Interval between bounces, in server ticks. | `10` | yes |
| `bounce-range` | How far to look for a bounce target. | `8` | yes |
| `spell` | [Sub-spell](Spell-chaining#sub-spells) to cast on each target. | `""` | no |

# Example:

```yaml
firechain:
    spell-class: ".targeted.ChainSpell"
    spell: pain
    bounces: 5
    bounce-range: 30
    interval: 10
    target-players: false
    target-non-players: true
    effects:
        eff1:
            position: line
            effect: particles
            particle-name: REDSTONE
            horiz-spread: 0.1
            vert-spread: 0.1
            color: FF0000
            count: 25
```
