[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/LeapSpell.java)

```yml
spell-class: ".instant.LeapSpell"
```

# Description
An [[instant spell]] that propels the caster in a certain direction depending on the options set. Compare this to the [[Velocity Spell]].

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `rotation` | Changes the direction of `forward-velocity` in degrees (Right: 90, left: -90, back: 180, etc.) | 0 | yes |
| `upward-velocity` | The speed at which the player is launched upward. Because of friction, you will need at least some upward velocity to properly move forward on the ground. Negative numbers will send you downward. | 15 | yes |
| `forward-velocity` | The speed at which the player is launched forward. Negative numbers will send you backwards. | 40 | yes |
| `client-only` | Whether to use packets or not. | false | no |
| `cancel-damage` | Whether or not the player should ignore the next instance of fall damage when using this spell. | true | no |
| `add-velocity-instead` | Whether velocity should be added instead of set. | false | no |
| `power-affects-velocity` | Whether spell power scales velocity. | true | yes |
| `land-spell` | [Sub-spell](Spell-chaining#sub-spells) to cast upon landing. (Only works if you take fall damage). | `""` | no |

# Example:

```yaml
leap:
    spell-class: ".instant.LeapSpell"
    name: leap
    cooldown: 6
    cast-item: stick
    cost:
        - mana 10
        - feather 1
    str-cost: "10 mana, 1 feather"
    forward-velocity: 40
    upward-velocity: 15
    cancel-damage: true
```
