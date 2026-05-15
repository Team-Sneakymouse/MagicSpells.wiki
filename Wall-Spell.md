[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/instant/WallSpell.java)

```yml
spell-class: ".instant.WallSpell"
```

# Description:

A spell used to create walls.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `wall-types` | List of [block types](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) the wall is made of. | `null` |
| `str-no-target` | Message sent to the caster when it's unable to create a wall. | `Unable to create a wall.` |
| `spell-on-break` | [[Sub-spell\|Spell-chaining#sub-spells]] which is casted at the broken wall block. | `""` |
| `y-offset` | Start height location | `-1` |
| `distance` | Distance of the wall. | `3` |
| `wall-width` | How many blocks wide? | `5` |
| `wall-depth` | How thick the wall is. | `1` |
| `wall-height` | Height of the wall. | `3` |
| `wall-duration` | how many ticks the wall is activated for. | `15` |
| `range` | How far the wall should be placed from where you cast it. | `3` |
| `check-plugins` | Whether it should check world-related plugins. | `true` |
| `prevent-drops` | Whether it should prevent block drops from the wall. | `true` |
| `always-on-ground` | Whether the wall should always be spawned at the ground. | `false` |
| `prevent-breaking` | Whether the wall is unable to break. | `false` |
| `check-plugins-per-block` | Whether it should check world-related plugins. | `true` |

# Example:

```yml
wall:
    spell-class: ".instant.WallSpell"
    name: wall
    description: Creates a temporary wall to block your enemies.
    cast-item: stick
    cooldown: 15
    range: 3
    wall-width: 5
    wall-height: 3
    wall-types:
        - stone
        - cobblestone
    wall-duration: 100
    cost:
        - mana 12
        - stone 2
    str-cost: 12 mana and 2 stone
    str-no-target: Unable to create a wall.
```
