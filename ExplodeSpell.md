[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ExplodeSpell.java)

```yml
spell-class: ".targeted.ExplodeSpell"
```

# Description
Targeted Spell. Creates an explosion at the targeted location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `backfire-chance` | Chance the explosion backfires on the caster. | `0` | yes |
| `explosion-size` | Size of the explosion. | `4` | yes |
| `damage-multiplier` | Damage multiplier. `0` means vanilla explosion damage. | `0` | yes |
| `add-fire` | Whether the explosion spreads fire. | `false` | no |
| `simulate-tnt` | Whether the explosion should simulate TNT. | `true` | no |
| `ignore-cancelled` | Whether a cancelled explosion event should still proceed. | `false` | no |
| `prevent-block-damage` | Whether blocks take explosion damage. | `false` | no |
| `prevent-player-damage` | Whether players take explosion damage. | `false` | no |
| `prevent-animal-damage` | Whether animals take explosion damage. | `false` | no |
| `power-affects-explosion-size` | Whether spell power multiplies `explosion-size`. | `true` | yes |
| `power-affects-damage-multiplier` | Whether spell power multiplies `damage-multiplier`. | `true` | yes |

# Spell Default:

```yaml
explode:
    spell-class: ".targeted.ExplodeSpell"
    name: explode
    spell-icon: tnt
    description: Create an explosion.
    cast-item: blaze_rod
    cooldown: 30
    range: 25
    explosion-size: 4
    backfire-chance: 3
    prevent-block-damage: false
    prevent-player-damage: false
    damage-multiplier: 10
    add-fire: false
    simulate-tnt: true
    ignore-cancelled: false
    cost:
        - mana 40
        - gunpowder 1
    str-cost: 40 mana and 1 gunpowder
    str-no-target: You cannot create an explosion there.
    str-cast-self: Boom!
    str-cast-others: Boom!
```
