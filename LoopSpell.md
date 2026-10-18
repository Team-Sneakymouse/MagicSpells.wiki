[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/LoopSpell.java)

```yml
spell-class: ".targeted.LoopSpell"
```

# Example:

```yaml
crime-darkarts-loop:
    spell-class: ".targeted.LoopSpell"
    delay: 100
    duration: 6000
    interval: 80
    require-entity-target: false
    cancel-on-death: true
    point-blank: false
    targeted: false
    spells: 
        - crime-darkarts-projectile(mode=FULL)
```

# Description
Targeted spell. The LoopSpell allows for the caster to repeatedly cast spells at either a target, the target's location or their own location for some duration of time and a certain amount of iterations. The `LoopSpell` can also be used without a target or location if the `targeted` option is set to `false`.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `iterations` | Defines how many total iterations the loop will do. If less than or equal to 0, the loop will last indefinitely unless duration is specified. | Integer | `0` | yes |
| `delay` | Defines how long, in ticks, before the loop starts. | Long | `0` | yes |
| `duration` | Defines how long, in ticks, the loop will last. If less than or equal to 0, the loop will last indefinitely unless `iterations` is specified. | Long | `0` | yes |
| `interval` | Defines how long, in ticks, the interval between casting the `spells`. | Long | `20` | yes |
| `y-offset` | Vertical offset when casting at a location | Double | `0` | no |
| `targeted` | If `true`, depending on `require-entity-target` and `point-blank`, the loop will target an entity or location. If `false`, spells will be cast without an entity or location target. | Boolean | `true` | yes |
| `point-blank` | If `true` and `require-entity-target`, the loop will target the initial location of the caster. | Boolean | `false` | yes |
| `stop-on-fail` | If `true`, if a spell fails to cast, the loop will stop. | Boolean | `false` | yes |
| `pass-targeting` | If `true`, the spell's can-target list will be passed down to targeted entity spells in spells when casting. | Boolean | `true` | yes |
| `cancel-on-death` | If `true`, dying will cancel the loop. Will always cancel if targeting a non-player entity. | Boolean | `false` | yes |
| `stop-on-success` | If `true`, if all spells succeed to cast, the loop will stop. | Boolean | `false` | yes |
| `require-entity-target` | If `true`, targets an entity for the loop. | Boolean | `false` | yes |
| `cast-random-spell-instead` | If `true`, the loop will instead randomly cast one spell in spells each iteration. | Boolean | `false` | yes |
| `skip-first` | If `true`, skips `loop-modifiers`, `variable-mods-loop`, `loop-target-modifiers`, `loop-location-modifiers` and `variable-mods-target-loop` on the first iteration of the loop. | Boolean | `false` | no |
| `skip-first-loop-modifiers` | If `true`, skip `loop-modifiers` on the first iteration of the loop. Uses the value of `skip-first` as its default. | Boolean | `skip-first` | no |
| `skip-first-variable-mods-loop` | If `true`, skip `variable-mods-loop` on the first iteration of the loop. Uses the value of `skip-first` as its default. | Boolean | `skip-first` | no |
| `skip-first-loop-target-modifiers` | If `true`, skip `loop-target-modifiers` on the first iteration of the loop. Uses the value of `skip-first` as its default. | Boolean | `skip-first` | no |
| `skip-first-loop-location-modifiers` | If `true`, skip `loop-location-modifiers` on the first iteration of the loop. Uses the value of `skip-first` as its default. | Boolean | `skip-first` | no |
| `skip-first-variable-mods-target-loop` | If `true`, skip `variable-mods-target-loop` on the first iteration of the loop. Uses the value of `skip-first` as its default. | Boolean | `skip-first` | no |
| `str-fade-self` | Message sent to the caster when the loop ends. | String | "" | no |
| `str-fade-target` | Message sent to the target when the loop ends. | String | "" | no |
| `spell-on-end` | [Sub-spell](Spell-chaining#sub-spells) casted when the loop ends. | String | `null` | no |
| `spells` | List of [sub-spells](Spell-chaining#sub-spells) casted on each iteration of the loop. | String List | `null` | no |
| `variable-mods-loop` | List of [variable modifications](Variable-Modification#variable-mods-type) performed on the caster on each iteration of the loop. Performed before `loop-modifiers` and `loop-target-modifiers` are checked. | String List | `null` | no |
| `variable-mods-target-loop` | List of [variable modifications](Variable-Modification#variable-mods-type) performed on the target on each iteration of the loop. Performed before `loop-modifiers` and `loop-target-modifiers` are checked. | String List | `null` | no |
| `loop-modifiers` | List of [[modifiers]] checked at the beginning of each iteration of the loop. Checked after `variable-mods-loop` and `variable-mods-target-loop` are performed. | String List | `null` | no |
| `loop-target-modifiers` | List of target [[modifiers]] checked at the beginning of each iteration of the loop. Checked after `variable-mods-loop` and `variable-mods-target-loop` are performed. | String List | `null` | no |
| `loop-location-modifiers` | List of location [[modifiers]] checked at the beginning of each iteration of the loop. Checked after `variable-mods-loop` and `variable-mods-target-loop` are performed. | String List | `null` | no |

```yaml
#Increments a variable by 1 each time a loop occurs.
#When the variable reaches its maximum value, the loop ends.
variables:
    increasingvar:
          type: player
          permanent: false
          default: 0
          min: 0
          max: 10

IncreasingVariableLoop:
    spell-class: ".targeted.LoopSpell"
    require-entity-target: false
    variable-mods-loop: 
        - increasingvar +1
    str-fade-self: "The variable has reached its maximum value of %var:increasingvar%"
    spells:
        - IncreasingVarDummy(mode=full)
    loop-modifiers:
        - variable increasingvar=10 denied

IncreasingVarDummy:
    spell-class: ".targeted.DummySpell"
    target-self: true
    str-cast-self: "The current value of the variable is %var:increasingvar%"
    helper-spell: true
```
