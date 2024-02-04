[Source Code](https://github.com/MomoPewpew/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/ReplaceBlockDataSpell.java)

```yml
spell-class: ".targeted.ReplaceBlockDataSpell"
```

# Description:

A targeted spell - replace specific block data using strings.

> When replacing "open=false" with "open=true" or vice versa, this spell will also force lidded blocks into the open position

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `y-offset` | Modifies the start height location. | 0 |
| `radius-up` | Radius of the spell up. | 0 |
| `radius-down` | Radius of the spell down. | 0 |
| `radius-horiz` | Horizontal radius of the spell. | 0 |
| `circle-shape` | Whether the horizontal radius of the AOE should be circular.  | Boolean | `false` |
| `point-blank` | Should it target blocks at the caster's location? | false |
| `power-affects-radius` | Should spell power affect radius? | false |
| `check-plugins` | Let plugins recognise the modification of this block by the player. | true |
| `replace` | List of BlockData strings to replace. | null |
| `replace-with` | The new string to replace the old one with. | null |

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
