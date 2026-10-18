[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/LocationVariableSpell.java)

```yml
spell-class: ".targeted.LocationVariableSpell"
```

# Location Variable Spell

The **LocationVariableSpell** is a targeted location spell that allows you to define regions (cuboids or cylinders) and associate them with a variable value at runtime. This is useful for creating zone-based effects or data tracking (e.g., claiming land, setting temperature zones, etc.).

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

## Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `variable` | The name of the `locationvariable` or `locationstringvariable` to modify. | String | `""` | no |
| `value` | The value to set for the new region. Supports [expressions](Expression). | String | `"0"` | no |
| `shape` | The shape of the region. Valid values: `cuboid`, `cylinder`. | String | `cuboid` | no |
| `offset-x` | (Cuboid only) The X offset from the targeted block to define the second corner. | Integer | `0` | no |
| `offset-y` | (Cuboid only) The Y offset from the targeted block to define the second corner. | Integer | `0` | no |
| `offset-z` | (Cuboid only) The Z offset from the targeted block to define the second corner. | Integer | `0` | no |
| `radius` | (Cylinder only) The radius of the cylinder. | Double | `0` | no |
| `height-up` | (Cylinder only) How many blocks the cylinder extends upwards from the target. | Integer | `0` | no |
| `height-down` | (Cylinder only) How many blocks the cylinder extends downwards from the target. | Integer | `0` | no |

## Overlapping Regions:
If a newly defined region overlaps with an existing region for the *same variable*, the new region will subsume the overlapping blocks. The old region will be updated to exclude those blocks, or removed entirely if no blocks remain.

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

### Storing cauldron contents:
```yaml
variables:
    charges_left:
        type: location
        min: 0
        max: 8
        default: 4
        permanent: false
    offset_y:
        type: location
        min: -1
        max: 1
        default: 0
        permanent: false

cauldron-main:
    spell-class: ".targeted.PulserSpell"
    helper-spell: false
    total-pulses: 999999
    interval: 20
    max-distance: 9999
    block-type: cauldron
    only-count-on-success: true
    cap-per-player: 999
    spells-on-place:
        - LocationVariableSpell-charges
        - LocationVariableSpell-offsetY
    spells-on-right-click:
        - decrement_variable(mode=FULL)
    spells:
        - blockDisplay

blockDisplay:
    spell-class: ".targeted.DummySpell"
    helper-spell: false
    effects:
        fluid: 
            position: target
            effect: entity
            offset: -0.4,-0.3,-0.4
            rotation: 0
            entity:
                entity: block_display
                block: light_blue_stained_glass
                duration: 21
                transformation:
                    left-rotation: 0,0,0,1
                    right-rotation: 0,0,0,1
                    translation: '0,%locationvar:offset_y:1%,0'
                    scale: 0.8,0.6,0.8

LocationVariableSpell-charges:
    spell-class: ".targeted.LocationVariableSpell"
    helper-spell: false
    variable: charges_left
    value: 8
    shape: cuboid
    offset-x: 0
    offset-y: 0
    offset-z: 0

LocationVariableSpell-offsetY:
    spell-class: ".targeted.LocationVariableSpell"
    helper-spell: false
    variable: offset_y
    value: 0
    shape: cuboid
    offset-x: 0
    offset-y: 0
    offset-z: 0

decrement_variable:
    spell-class: ".targeted.DummySpell"
    helper-spell: false
    require-entity-target: false
    variable-mods-location:
        - charges_left -1
        - 'offset_y =0.0-((8-%locationvar:charges_left%)*(0.4/8))'
```