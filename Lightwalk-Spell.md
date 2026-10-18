[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/LightwalkSpell.java)

```yml
spell-class: ".buff.LightwalkSpell"
```

# Targeting:
This spell can only be cast by/on players.

# Description
A buff spell that lights up the player's path.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the player moves.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `y-offset` | Offset of the light block along the y-axis. | 0 | no |
| `block-type` | [Block](Other-Data-Types#block-data) used as the light source. | `light` | no |
| `allowed-types` | [Material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) list of blocks the light source may replace. | `[air]` | no |

# Example:
```yml
glowstone-walk:
    spell-class: ".buff.LightwalkSpell"
    cast-item: golden_boots
    description: Light your path.
    block-type: glowstone
    y-offset: -1
    allowed-types:
        - grass_block
    cost:
        - mana 25
        - torch 3
    use-cost:
        - torch 1
    use-cost-interval: 25
    str-cost: 25 mana and 3 torches, plus 1 torch occasionally
    str-cast-self: Light appears at your feet.
    str-fade: The light at your feet goes out.

light-walk:
    spell-class: ".buff.LightwalkSpell"
    block-type: light[level=15]
    y-offset: 0
    allowed-types: [air]
```
