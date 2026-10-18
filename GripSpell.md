[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/GripSpell.java)

```yml
spell-class: ".targeted.GripSpell"
```

# Description
Targeted spell. Teleports the targeted entity to your location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `y-offset` | Height offset of the teleport location. (overrides relative-offset) | `0` | yes |
| `location-offset` | Forward offset of the teleport location. (overrides relative-offset) | `0` | yes |
| `check-ground` | Defines whether the spell should check ground while gripping the target. | `true` | no |
| `relative-offset` | Relative offset of the teleport location. | `1,1,0` | no |
| `str-cant-grip` | Message sent to the caster when the target cannot be teleported. | "" | no |

# Example:

```yaml
grip:
    spell-class: ".targeted.GripSpell"
    range: 100
    can-target: players,nonplayers
    relative-offset: 5,1,0
    str-cant-grip: "Cant teleport your target there!"
```
