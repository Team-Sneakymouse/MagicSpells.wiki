# Location Variable Spell

The **LocationVariableSpell** is a targeted location spell that allows you to define regions (cuboids or cylinders) and associate them with a variable value at runtime. This is useful for creating zone-based effects or data tracking (e.g., claiming land, setting temperature zones, etc.).

## Configuration:

| Option | Description | Type | Default |
|---|---|---|---|
| `variable` | The name of the `locationvariable` or `locationstringvariable` to modify. | String | "" |
| `value` | The value to set for the new region. Supports [[expressions\|Expression]]. | String | "0" |
| `shape` | The shape of the region. Valid values: `cuboid`, `cylinder`. | String | `cuboid` |
| `offset-x` | (Cuboid only) The X offset from the targeted block to define the second corner. | Int | 0 |
| `offset-y` | (Cuboid only) The Y offset from the targeted block to define the second corner. | Int | 0 |
| `offset-z` | (Cuboid only) The Z offset from the targeted block to define the second corner. | Int | 0 |
| `radius` | (Cylinder only) The radius of the cylinder. | Int | 0 |
| `height-up` | (Cylinder only) How many blocks the cylinder extends upwards from the target. | Int | 0 |
| `height-down` | (Cylinder only) How many blocks the cylinder extends downwards from the target. | Int | 0 |

## Examples:

### Definining a Cuboid Region:
This spell defines a 5x5x5 cuboid region centered around the targeted block and sets the variable `zone_id` to `10`.
```yaml
define_zone:
    spell-class: ".targeted.LocationVariableSpell"
    variable: zone_id
    value: 10
    shape: cuboid
    offset-x: 2
    offset-y: 2
    offset-z: 2
```

### Defining a Cylinder Region:
This spell defines a cylinder with a radius of 10 and a height of 5 (2 up, 2 down) and sets the variable `biome_type` to `Forest`.
```yaml
set_forest:
    spell-class: ".targeted.LocationVariableSpell"
    variable: biome_type
    value: "Forest"
    shape: cylinder
    radius: 10
    height-up: 2
    height-down: 2
```

### Overlapping Regions:
If a newly defined region overlaps with an existing region for the *same variable*, the new region will subsume the overlapping blocks. The old region will be updated to exclude those blocks, or removed entirely if no blocks remain.
