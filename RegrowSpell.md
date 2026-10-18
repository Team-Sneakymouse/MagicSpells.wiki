[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/RegrowSpell.java)

```yml
spell-class: ".targeted.RegrowSpell"
```

# Description
A targeted spell that regrows sheep's wool.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `wool-color` | Color of the wool. | "" | no |
| `force-wool-color` | Should it force the wool's color? | `false` | no |
| `random-wool-color` | Should it make the wool color random? | `false` | no |

# Example:

```yaml
RegrowSpell:
    spell-class: ".targeted.RegrowSpell"
    force-wool-color: true
    wool-color: white
```
