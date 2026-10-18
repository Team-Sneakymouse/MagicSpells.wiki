[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/WallSpell.java)

```yml
spell-class: ".instant.WallSpell"
```

# Description
A spell used to create walls.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `wall-types` | List of [block types](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) the wall is made of. | null | no |
| `str-no-target` | Message sent to the caster when it's unable to create a wall. | Unable to create a wall. | no |
| `spell-on-break` | [[Sub-spell\|Spell-chaining#sub-spells]] which is casted at the broken wall block. | "" | no |
| `y-offset` | Start height location. | -1 | yes |
| `distance` | Distance of the wall. | 3 | yes |
| `wall-width` | How many blocks wide. | 5 | yes |
| `wall-depth` | How thick the wall is. | 1 | yes |
| `wall-height` | Height of the wall. | 3 | yes |
| `wall-duration` | How many ticks the wall is activated for. | 15 | yes |
| `check-plugins` | Whether it should check world-related plugins. | true | no |
| `prevent-drops` | Whether it should prevent block drops from the wall. | true | no |
| `always-on-ground` | Whether the wall should always be spawned at the ground. | false | no |
| `prevent-breaking` | Whether the wall is unable to break. | false | no |
| `check-plugins-per-block` | Whether it should check world-related plugins per block. Defaults to the same value as `check-plugins`. | same as `check-plugins` | no |
| `power-affects-wall-width` | Whether spell power multiplies wall width. | true | yes |
| `power-affects-wall-height` | Whether spell power multiplies wall height. | true | yes |
| `power-affects-wall-duration` | Whether spell power multiplies wall duration. | true | yes |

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
