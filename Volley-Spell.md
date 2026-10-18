[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/VolleySpell.java)

```yml
spell-class: ".targeted.VolleySpell"
```

# Description
A targeted spell that shoots a large number of arrows at a targeted block.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `fire` | How long to set the targets on fire. | 0 | yes |
| `arrows` | The amount of arrows to shoot in total. | 10 | yes |
| `remove-delay` | How long to wait before erasing the arrows that land in the ground. | 0 | yes |
| `shoot-interval` | Time between arrows firing, in ticks. | 0 | yes |
| `knockback-strength` | Strength of the knockback. | 0 | yes |
| `speed` | The velocity to apply to the arrows shot. | 20 | yes |
| `spread` | How wide a spray the arrows should cover. | 150 | yes |
| `damage` | Damage dealt by arrows. | 4 | yes |
| `y-offset` | Start height offset of the location. | 3 | yes |
| `gravity` | Whether to apply gravity to the arrows. | true | no |
| `critical` | Should the arrow have a critical effect? | false | no |
| `no-target` | Whether to require a target for the spell. | false | no |
| `power-affects-speed` | Whether power should affect the speed the arrows fly at. | false | yes |
| `power-affects-arrow-count` | Whether power should affect how many arrows get fired. | true | yes |
| `add-pitch` | How much extra pitch should be added to the fired arrows. | 0 | no |

# Example:

```yaml
volley:
    spell-class: ".targeted.VolleySpell"
    name: volley
    cast-item: blaze_rod
    cooldown: 45
    range: 30
    arrows: 10
    speed: 20
    spread: 150
```
