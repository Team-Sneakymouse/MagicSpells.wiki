[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/StonevisionSpell.java)

```yml
spell-class: ".buff.StonevisionSpell"
```

# Targeting:
This spell can only be cast by/on players.

# Description
A buff spell that turns nearby blocks into any other block, client-side only.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the player moves.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | The radius that blocks get turned into the replacement material. | 4 | yes |
| `unobfuscate` | If you are running a plugin that obfuscates ore, set this to true so the player can see the real ores. Leave false if unused to save resources. | false | no |
| `material` | [Block](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) shown in place of `transparent-types`. | `BARRIER` | no |
| `transparent-types` | A list of [blocks](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to replace client-side. | null | no |

# Example:
```yml
stonevision:
    spell-class: ".buff.StonevisionSpell"
    name: stonevision
    spell-icon: stone
    description: See through stone.
    cast-item: book
    range: 4
    transparent-types:
        - stone
    unobfuscate: false
    material: barrier
    cooldown: 60
    duration: 30
    cost:
        - mana 50
        - stone 2
        - glass 2
    str-cost: 50 mana, 2 stone, and 2 glass
    str-cast-self: You can see through stone!
    str-fade: You can no longer see through stone.
```
