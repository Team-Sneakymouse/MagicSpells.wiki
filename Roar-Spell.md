[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/RoarSpell.java)

```yml
spell-class: ".instant.RoarSpell"
```

# Description
Instant Spell that forces nearby enemies to attack you.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | Radius of the spell. | 8 | yes |
| `str-no-target` | Message sent to the caster when there are no targets. | No targets found. | no |
| `cancel-if-no-targets` | Whether the spell should be cancelled when there are no targets. | true | no |

# Example:

```yaml
roar:
    spell-class: ".instant.RoarSpell"
    name: roar
    description: Forces nearby enemies to attack you.
    cast-item: book
    cooldown: 15
    radius: 8
    can-target: monsters
    cost:
        - mana 10
    str-cost: 10 mana
    str-cast-self: "You roar, causing nearby enemies to attack you."
    str-cast-others: "%a roars loudly!"
```
