[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/DowseSpell.java)

```yml
spell-class: ".instant.DowseSpell"
```

# Description
Instant spell. Finds blocks or entities in a certain radius.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `block-type` | The [block type](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/Material.html) to find. Overrides entity-type. | `""` | no |
| `entity-type` | The [entity type](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/entity/EntityType.html) to find. | `""` | no |
| `str-not-found` | The message that is displayed when the block is not found. | No dowsing target found. | no |
| `radius` | The search radius. | 4 | yes |
| `set-compass` | Whether to set the compass target to the found block/entity. | true | no |
| `rotate-player` | Whether to rotate the player to face the found block/entity. | true | no |
| `power-affects-radius` | Whether spell power scales the radius. | true | yes |

# Examples:

```yaml
dowse:
    spell-class: ".instant.DowseSpell"
    name: dowse
    description: Dowse for iron ore.
    cast-item: book
    cooldown: 60
    block-type: iron_ore
    entity-type: ""
    radius: 4
    rotate-player: true
    set-compass: true
    cost:
        - mana 35
        - stone 2
    str-cost: 35 mana and 2 stone blocks
    str-cast-self: There is iron ore nearby.
    str-not-found: No iron ore found nearby.
```

```yaml
mob_dowse:
    spell-class: ".instant.DowseSpell"
    name: mobdowse
    description: Checks if there are nearby creepers!.
    cast-item: book
    cooldown: 60
    block-type: ""
    entity-type: "creeper"
    radius: 10
    rotate-player: true
    set-compass: true
    cost:
        - mana 35
    str-cost: 35 mana
    str-cast-self: There is creeper nearby.
    str-not-found: No creeper found nearby.
```
