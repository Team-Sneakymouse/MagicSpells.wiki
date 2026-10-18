[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ReplaceBlockDataSpell.java)

```yml
spell-class: ".targeted.ReplaceBlockDataSpell"
```

# Description
A targeted spell - replace specific block data using strings.

> When replacing "open=false" with "open=true" or vice versa, this spell will also force lidded blocks into the open position.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `y-offset` | Modifies the start height location. | 0 | yes |
| `radius-up` | Radius of the spell up. | 0 | yes |
| `radius-down` | Radius of the spell down. | 0 | yes |
| `radius-horiz` | Horizontal radius of the spell. | 0 | yes |
| `point-blank` | Should it target blocks at the caster's location? | false | no |
| `power-affects-radius` | Should spell power affect radius? | false | yes |
| `circle-shape` | Whether the horizontal radius of the AOE should be circular. | false | no |
| `check-plugins` | Let plugins recognise the modification of this block by the player. | true | no |
| `replace` | List of BlockData strings to replace. | null | no |
| `replace-with` | List of BlockData strings to replace the old ones with (paired by index with `replace`). | null | no |

# Example:

```yml
replaceBlockDataSpell:
    spell-class: ".targeted.ReplaceBlockDataSpell"
    radius-up: 1
    radius-down: 1
    replace:
        - "open=false"
        - "lit=false"
    replace-with:
        - "open=true"
        - "lit=true"
```
