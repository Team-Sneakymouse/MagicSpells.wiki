[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ReplaceSpell.java)

```yml
spell-class: ".targeted.ReplaceSpell"
```

# Description
A targeted spell - replaces the targeted block.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `y-offset` | Modifies the start height location. | 0 | yes |
| `radius-up` | Radius of the spell up. | 1 | yes |
| `radius-down` | Radius of the spell down. | 1 | yes |
| `radius-horiz` | Horizontal radius of the spell. | 1 | yes |
| `duration` | Duration of the block replacement (in ticks). `0` means permanent. | 0 | yes |
| `point-blank` | Should it target blocks at the caster's location? | false | no |
| `check-plugins` | Let plugins recognise the modification of this block by the player. | true | no |
| `apply-physics` | Should a block update be forced when the replace occurs or is undone? | false | no |
| `check-is-supported` | Should a check be made for whether the location is a valid position for this block? | same as `apply-physics` | no |
| `replace-random` | Should it replace blocks with random blocks from `replace-with`? | true | no |
| `power-affects-radius` | Should spell power affect radius? | false | yes |
| `resolve-duration-per-block` | If true, `duration` ConfigData is resolved separately for each replaced block. | false | no |
| `circle-shape` | Whether the horizontal radius of the AOE should be circular. | false | no |
| `merge-block-data` | Should the new block take over some of the block data from the original block? This may prevent you from setting block data manually. | true | no |
| `affects-containers` | If `replace-blocks` is `all` and this is set to false, this spell will not affect containers. | false | no |
| `replace-blocks` | List of [blocks](Other-Data-Types#block-data) which can be replaced by other blocks. List `all` to allow all blocks. | null | no |
| `replace-with` | List of [blocks](Other-Data-Types#block-data) which should replace blocks from the `replace-blocks` list. Every entry in this list accepts a pipe-separated list of blocks, and uses % as a weighting sign. e.g. `5%dirt|10%sand`. If `same` is used as a block, the ReplaceSpell will do nothing. | null | no |
| `replace-blacklist` | List of [blocks](Other-Data-Types#block-data) which are irreplaceable. | null | no |

# Example:

```yml
replaceSpell:
    spell-class: ".targeted.ReplaceSpell"
    point-blank: true
    radius-up: 5
    radius-down: 5
    radius-horiz: 5
    replace-random: false
    duration: 100
    replace-blocks:
        - sand
    replace-with:
        - 1%dirt|1%stone|98%null
```
