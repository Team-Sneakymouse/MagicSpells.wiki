[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/GillsSpell.java)

```yml
spell-class: ".buff.GillsSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that allows the entity to breathe underwater.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment on `tick-interval`.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `head-block` | [Material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) name of the head block. | `GLASS` | no |
| `head-effect` | Whether the player gets a block placed on their head. | true | no |
| `refill-air-bar` | Whether the player's air bar should be refilled. | true | no |

# Example:
```yml
gills:
    spell-class: ".buff.GillsSpell"
    name: gills
    description: Allows you to breathe underwater.
    cast-item: book
    head-effect: true
    cooldown: 60
    duration: 300
    num-uses: 5
    cost:
        - mana 50
        - sugar_cane 1
    use-cost:
        - sugar_cane 1
    use-cost-interval: 1
    str-cost: 50 mana and 1 sugar cane, plus 1 sugar cane few seconds
    str-cast-self: You form gills on your neck!
    str-fade: Your gills disappear.
```
