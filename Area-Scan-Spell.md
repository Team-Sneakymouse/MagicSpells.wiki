[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/AreaScanSpell.java)

```yml
spell-class: ".targeted.AreaScanSpell"
```

> [!WARNING]
> Introduced in 4.0 Beta 13.

# [`targeting` cast argument values](Cast-arguments#targeting):

| Value | Supported |
|:------|:---------:|
| `entity` | `false` |
| `location` | `true` |
| `entity_from_location` | `false` |

# Description
Capable of searching for blocks within a certain radius and casting spells on them.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
**Since 4.0 Beta 13** some of these options support dynamic values through [numeric](Expression#function) or [string](Expression#string) expressions (see the ConfigData column).

| Option | Description | Type | Default Value | ConfigData |
|:-------|:------------|:----:|:-------:|:--------------------:|
| `radius` or `x-radius`, `y-radius` & `z-radius` | Outer scan radius. Axis-specific keys default to `radius` when omitted. | Integer | `0` | yes |
| `inner-radius` or `inner-x-radius`, `inner-y-radius` & `inner-z-radius` | Defines an inner radius which can be used to create hollow shapes or make the inner radius more preferable for targeting when used with `inner-tolerance`. Axis-specific keys default to `inner-radius` when omitted. | Integer | `-1` | yes |
| `max-blocks` | Maximum amount of blocks to scan. `0` means unlimited. | Integer | `0` | yes |
| `tolerance` | Used when determining what falls into the scanned area when `shape` takes the value of `x_cylinder`, `y_cylinder`, `z_cylinder`, or `ellipsoid`. A value lesser than one is more strict (and thus, fewer blocks are scanned), while a value greater than one is more lax (and thus, more blocks are scanned). | Float | `1` | yes |
| `inner-tolerance` | Used for the inner radius when determining what falls into the scanned area when `shape` takes the value of `x_cylinder`, `y_cylinder`, `z_cylinder`, or `ellipsoid`. A value lesser than one is more strict (and thus, fewer blocks are scanned), while a value greater than one is more lax (and thus, more blocks are scanned). | Float | `tolerance` (`1`) | yes |
| `absolute-offset` | Absolute offset applied to the scan origin. | [Vector](Other-Data-Types#vector) | `"0,0,0"` | no |
| `relative-offset` | Relative offset applied to the scan origin (rotated with the origin's yaw/pitch). | [Vector](Other-Data-Types#vector) | `"0,0,0"` | no |
| `shape` | Shape of the scan. Supported options are `box`, `x_cylinder`, `y_cylinder`, `z_cylinder`, and `ellipsoid`. | String | `"box"` | yes |
| `x-variable`, `y-variable` & `z-variable` | If a block is successfully found, its coordinates are saved to the variables specified in these options. This occurs before targeting events for the block. | String | `null` | no |
| `spell` | Defines a sub-spell to cast when a block is successfully found. **Since 4.0 Beta 14** if the sub-spell supports targeting a location, the block found is supplied as the target. | String | `null` | no |
| `point-blank` | When true, the caster's location is targeted instead. | Boolean | `false` | no |
| `block-coords` | The blocks scanned when casting the spell are reached by applying an offset to the origin location of the spell. When `block-coords: true`, the origin's coordinates are modified to be block coordinates, eliminating the fractional component of the coordinates. | Boolean | `false` | no |
| `fail-if-not-found` | If `true`, the cast fails when no matching blocks are found. | Boolean | `true` | no |
| `power-affects-radius` | Whether spell power multiplies the scan radii. | Boolean | `true` | yes |
| `power-affects-max-blocks` | Whether spell power multiplies `max-blocks`. | Boolean | `true` | yes |
| `blocks` | When defined, any blocks scanned must match at least one of the block data specified. | [Block data](Other-Data-Types#block-data) String List | `null` | no |
| `denied-blocks` | When defined, any blocks scanned must not match any of the block data specified. | [Block data](Other-Data-Types#block-data) String List | `null` | no |
