[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/SlimeSizeSpell.java)

```yml
spell-class: ".targeted.SlimeSizeSpell"
```

# Description
Targeted Spell. Sets a slime's size.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `size` | Sets the slime's size through [variable modification](Variable-Modification#varmod). | `=5` | no |
| `min-size` | Minimum size. | 0 | yes |
| `max-size` | Maximum size. | 20 | yes |

# Example:

```yaml
slime:
    spell-class: ".targeted.SlimeSizeSpell"
    cast-item: stick
    cooldown: 15
    size: =2
```
