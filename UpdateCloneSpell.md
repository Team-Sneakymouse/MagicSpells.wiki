[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/UpdateCloneSpell.java)

```yml
spell-class: ".targeted.UpdateCloneSpell"
```

# Description
A targeted spell that updates all fake players that were spawned by the CloneSpell in an area.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `distance-x` | Maximum clone distance across the x-axis. | 1 | yes |
| `distance-y` | Maximum clone distance across the y-axis. | 1 | yes |
| `distance-z` | Maximum clone distance across the z-axis. | 1 | yes |

# Example:

```yaml
updateClones:
    spell-class: ".targeted.UpdateCloneSpell"
    distance-x: 50
    distance-y: 50
    distance-z: 50
```
