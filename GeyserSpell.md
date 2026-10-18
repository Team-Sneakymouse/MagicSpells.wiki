[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/GeyserSpell.java)

```yml
spell-class: ".targeted.GeyserSpell"
```

# Description
Targeted spell. Create a block geyser that shoots your enemy into the air.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `damage` | Damage dealt by the geyser. | `0` | yes |
| `velocity` | Velocity applied to the entity. | `10` | yes |
| `geyser-height` | Height of the geyser. | `4` | yes |
| `animation-speed` | The animated speed of the geyser. | `2` | yes |
| `ignore-armor` | Should the spell's damage ignore armor? | `false` | no |
| `check-plugins` | Should the spell check damage-related plugins? | `true` | no |
| `power-affects-damage` | Whether spell power multiplies damage. | `true` | yes |
| `avoid-damage-modification` | Should the spell avoid damage modification? | `false` | no |
| `geyser-type` | [Block data](Other-Data-Types#block-data) | water | yes |

```yaml
geyser:
    spell-class: ".targeted.GeyserSpell"
    name: geyser
    spell-icon: water
    description: Create a geyser of water at your enemy's feet.
    cast-item: blaze_rod
    range: 20
    damage: 0
    velocity: 10
    animation-speed: 2
    geyser-height: 4
    geyser-type: water
    ignore-armor: false
    can-target: players,monsters
    check-plugins: true
    cost:
        - mana 10
    str-cost: 10 mana
    str-cast-self: You create a geyser at your enemy's feet.
    str-no-target: No target found.
```
