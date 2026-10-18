[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/VelocitySpell.java)

```yml
spell-class: ".instant.VelocitySpell"
```

# Description
Instant spell. A spell that sets your velocity upon the direction you are looking at. Spell power affects this spell.

While not officially a targeted spell, VelocitySpell implements "TargetedEntitySpell" and "TargetedEntityFromLocationSpell", so it can
be casted on entities through the use of other targeted spells.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Variable Type | Default Value | ConfigData |
|---|---|---|---|---|
| `speed` | The speed of the velocity. | Double | 40 | yes |
| `cancel-damage` | Defines if the velocity change should cause fall damage. | Boolean | true | no |
| `add-velocity-instead` | Whether the velocity should be added instead of set. | Boolean | false | no |
| `power-affects-speed` | Whether spell power multiplies the speed. | Boolean | true | yes |

# Example:

```yaml
velocity:
    spell-class: ".instant.VelocitySpell"
    speed: 40
    cancel-damage: false
```
