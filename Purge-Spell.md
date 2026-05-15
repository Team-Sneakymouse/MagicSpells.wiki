[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/instant/PurgeSpell.java)

```yml
spell-class: ".instant.PurgeSpell"
```

# Description:

An instant spell that kills all monsters and animals around you.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `radius` | Radius of the spell. | 15 |
| `entities` | Entity list (if null, can target all entities). | null |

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
