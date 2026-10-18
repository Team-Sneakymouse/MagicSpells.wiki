[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ForcetossSpell.java)

```yml
spell-class: ".targeted.ForcetossSpell"
```

# Description
Targeted Spell. Throws your opponent.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `damage` | Defines the damage. | Integer | `0` | yes |
| `vertical-force` | Defines the vertical force. | Double | `10` | yes |
| `horizontal-force` | Defines horizontal force. | Double | `20` | yes |
| `rotation` | Defines the degrees to rotate the target. | Float | `0` | yes |
| `check-plugins` | Defines if events should be registered by other plugins. | Boolean | `true` | yes |
| `power-affects-force` | Defines if spell power should affect force. | Boolean | `true` | yes |
| `add-velocity-instead` | Defines if the velocity should be added instead of set. | Boolean | `false` | no |
| `avoid-damage-modification` | Defines if damage should be modified by, for example, held items. | Boolean | `true` | yes |

# Example:

```yaml
forcetoss:
    spell-class: ".targeted.ForcetossSpell"
    name: forcetoss
    description: Magically throw an enemy into the air.
    cast-item: blaze_rod
    cooldown: 5
    range: 15
    damage: 0
    horizontal-force: 30
    vertical-force: 15
    can-target: players,monsters
    check-plugins: true
    cost:
        - mana 10
    str-cost: 10 mana
    str-no-target: No target found.
    str-cast-self: You push back your enemy!
    str-cast-others: "%a pushes back his enemy."
```
