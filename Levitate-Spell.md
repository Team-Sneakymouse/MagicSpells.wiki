[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/LevitateSpell.java)

```yml
spell-class: ".targeted.LevitateSpell"
```

# Description
A targeted spell that levitates the targeted player, following your mouse movements. Can be set to pull the target in as well.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `tick-rate` | How often to pull the target towards the player's mouse. Lower numbers can cause lag, but are more accurate and steady, while higher numbers can cause the target to be thrown around somewhat. | `5` | yes |
| `duration` | Time in ticks that the spell will last. | `10` | yes |
| `y-offset` | Modifies the y-offset of the location. | `0` | yes |
| `min-distance` | The minimum distance the target can be. Mostly used to counterbalance distance-change. | `1` | yes |
| `max-distance` | The maximum distance the target can be. | `200` | yes |
| `distance-change` | How many blocks to pull the target towards the caster. | `0` | yes |
| `cancel-on-spell-cast` | Whether to cancel the levitation if you cast another spell (see below). | `false` | no |
| `cancel-on-item-switch` | Whether to cancel the levitation if you switch items. | `true` | no |
| `cancel-on-take-damage` | Whether to cancel the levitation if you take damage. | `true` | no |
| `toggle` | Whether to cancel the levitation if you cast this spell a second time. | `true` | no |

This spell uses [[Spell Filter]] options (`spells`, `denied-spells`, `spell-tags`, `denied-spell-tags`).

# Example:

```yaml
Levitate:
    spell-class: ".targeted.LevitateSpell"
    tick-rate: 5
    duration: 200
    distance-change: 20
    range: 25
    min-distance: 5
    cancel-on-item-switch: true
    cancel-on-spell-cast: false
    cancel-on-take-damage: true
```
