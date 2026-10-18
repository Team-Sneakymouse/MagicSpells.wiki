[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/PurgeSpell.java)

```yml
spell-class: ".instant.PurgeSpell"
```

# Description
An instant spell that kills all monsters and animals around you.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | Radius of the spell. | 15 | yes |
| `power-affects-radius` | Whether spell power multiplies the radius. | true | yes |
| `entities` | Entity type list. If null or empty, any living entity in range (subject to the spell's target list) can be purged. | null | no |

# Example:

```yaml
purge:
    spell-class: ".instant.PurgeSpell"
    name: purge
    description: Kill all monsters and animals around you.
    cast-item: bone
    cooldown: 60
    radius: 8
    can-target: monsters,animals
    cost:
        - mana 50
    str-cost: 50 mana
    str-cast-self: You purge all life around you.
    str-cast-others: "%a purges all nearby life."
```
