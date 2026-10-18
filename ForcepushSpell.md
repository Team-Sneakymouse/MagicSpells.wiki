[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ForcepushSpell.java)

```yml
spell-class: ".instant.ForcepushSpell"
```

# Description
Instant spell. Pushes away nearby entities from the caster.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | Radius of the push. | 3 | yes |
| `pushback-force` | Force of the push. | 30 | yes |
| `additional-vertical-force` | Additional vertical force of the push. | 15 | yes |
| `max-vertical-force` | Max vertical force of the push. | 20 | yes |
| `power-affects-force` | Whether spell power scales the force. | true | yes |
| `add-velocity-instead` | Whether the spell should add velocity instead of setting it. | false | no |

# Example:

```yaml
forcepush:
    spell-class: ".instant.ForcepushSpell"
    name: forcepush
    cast-item: stick
    cooldown: 20
    radius: 8
    pushback-force: 20
    additional-vertical-force: 20
    max-vertical-force: 20
    description: Pushes away nearby enemies.
    cost:
        - mana 75
        - redstone 5
    str-cost: 75 mana, 5 redstone dust.
    str-cast-self: You push everyone away!
```
