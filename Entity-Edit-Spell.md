[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/EntityEditSpell.java)

```yml
spell-class: ".targeted.EntityEditSpell"
```

# Description
Targeted entity spell: You can edit the entity's attributes using this spell.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|--------|-------------|---------------|------------|
| `attributes` | [Attribute list](Other-Data-Types#attributes). Individual attribute values support ConfigData expressions. | `null` | yes |
| `toggle` | If `true`, re-casting toggles the applied attribute modification off. | `false` | no |

# Example:

```yml
speed:
    spell-class: ".targeted.EntityEditSpell"
    always-granted: true
    cast-item: stick
    toggle: false
    attributes:
      - generic_movement_speed 1 add_number
```
