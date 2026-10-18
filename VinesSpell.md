[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/VinesSpell.java)

```yml
spell-class: ".targeted.VinesSpell"
```

# Description
A targeted spell that makes vines grow on the targeted block.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `up` | How far to spread the vines up. | 3 | yes |
| `down` | How far to spread the vines down. | 1 | yes |
| `width` | How far to spread the vines horizontally. | 1 | yes |
| `animate-interval` | Interval between spawning vines. | 0 | yes |

# Example:

```yaml
vines:
    spell-class: ".targeted.VinesSpell"
    up: 3
    down: 3
    width: 0
    animate-interval: 5
```
