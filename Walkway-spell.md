[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/WalkwaySpell.java)

```yml
spell-class: ".buff.WalkwaySpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
Creates a magical walkway of blocks that always stays ahead of the entity. This spell can be glitchy - use the Windwalk Spell as an alternative.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the player moves.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `platform-type` | What [block](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) the platform is made of. | `OAK_WOOD` | no |
| `size` | How big the platform is. | 6 | yes |

# Example:
```yml
walkway:
    spell-class: ".buff.WalkwaySpell"
    name: walkway
    description: Summon a moving magical walkway to take you places.
    cast-item: book
    cooldown: 60
    platform-type: oak_wood
    size: 6
    cancel-on-logout: true
    cancel-on-teleport: true
    cost:
        - mana 50
        - oak_wood 1
    use-cost:
        - mana 15
        - oak_wood 1
    use-cost-interval: 15
    str-cost: 50 mana, plus 15 mana and 1 oak wood every 15 blocks
    str-cast-self: You summon a magical walkway.
    str-fade: Your magical walkway disappears.
```
