[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/CarpetSpell.java)

```yml
spell-class: ".buff.CarpetSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
Summon a carpet at the entity's feet. It will follow the entity as it moves. If it jumps, it will move up. If the entity is a player, they can sneak to make it move downwards.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the carpet moves.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `platform-block` | What [material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) the platform is made of. | `GLASS` | no |
| `size` | Size of the carpet platform. | `2` | yes |

# Example:
```yml
carpet:
    spell-class: ".buff.CarpetSpell"
    size: 2
    platform-block: glass
    duration: 10
```
