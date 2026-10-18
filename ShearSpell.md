[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ShearSpell.java)

```yml
spell-class: ".targeted.ShearSpell"
```

# Description
Targeted Spell. Shears the targeted sheep.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `wool-color` | Color of the wool. | "" | no |
| `min-wool-drop` | Minimal amount of wool to drop. | 1 | yes |
| `max-wool-drop` | Maximum amount of wool to drop. | 3 | yes |
| `drop-offset` | Offset of the drop. | 1 | yes |
| `force-wool-color` | Should wool's color be forced? | false | no |
| `random-wool-color` | Should the wool's color be random? | false | no |

# Example:

```yaml
shear:
    spell-class: ".targeted.ShearSpell"
    cooldown: 15
    wool-color: white
```
