[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/FillSpell.java)

```yml
spell-class: ".targeted.FillSpell"
```

# Description
A targeted spell that fills up a sphere shape from bottom to top with a flood fill algorithm.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `point-blank` | If `true`, fills at the caster's location instead of a targeted block. | `false` | no |
| `full-sphere` | If `false`, only fills blocks underneath the target (half sphere). | `true` | no |
| `max-fill-blocks` | Max blocks filled per cast. `-1` means unlimited. | `-1` | no |
| `to-replace` | List of [blocks](Other-Data-Types#block-data) the flood fill may replace. | `air` | no |
| `replace-with` | List of [blocks](Other-Data-Types#block-data) randomly chosen for placement. | `dirt` | no |
| `radius` | Radius of the sphere the algorithm attempts to flood. | `5` | no |

# Example:

```yaml
dirthose-replace:
    spell-class: ".targeted.FillSpell"
    full-sphere: false
    point-blank: false
    max-fill-blocks: 1
    to-replace:
        - air
        - sand
    replace-with:
        - dirt
    radius: 2
```
