[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/FlamewalkSpell.java)

```yml
spell-class: ".buff.FlamewalkSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that lights nearby targets on fire.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment on `tick-interval`.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | The area of effect to light things on fire from. | 8 | yes |
| `fire-ticks` | How long the fire should last, in ticks. | 80 | yes |
| `tick-interval` | How often to set new fires, in ticks. | 100 | no |
| `check-plugins` | Whether to check other plugins before setting entities on fire. | true | no |
| `power-affects-fire-ticks` | Whether spell power affects fire ticks. | true | yes |

# Example:
```yaml
Flamewalk:
    spell-class: ".buff.FlamewalkSpell"
    radius: 8
    fire-ticks: 80
    tick-interval: 100
```
