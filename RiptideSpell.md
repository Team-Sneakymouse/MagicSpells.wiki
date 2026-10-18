[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/RiptideSpell.java)

```yml
spell-class: ".targeted.RiptideSpell"
```

# Description
Targeted spell. Causes the entity to play the Riptide animation for a specified duration of time.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `duration` | Duration in ticks before the Riptide animation ends. Set to `0` for an infinite duration. | 40 | yes |

# Example:

```yaml
RiptideSpell:
    spell-class: ".targeted.RiptideSpell"
    duration: 40
```
