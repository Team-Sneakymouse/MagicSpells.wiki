[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/ResistSpell.java)

```yml
spell-class: ".buff.ResistSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that reduces the amount of damage taken from specified sources.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the entity resists a spell.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `multiplier` | Multiplier applied to matching damage. Values below 1 reduce damage. | 0.5 | yes |
| `power-affects-multiplier` | Whether spell power affects the multiplier. | true | yes |
| `normal-damage-types` | List of [damage causes](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/entity/EntityDamageEvent.DamageCause.html) to resist. | null | no |
| `spell-damage-types` | List of custom spell damage types to resist. | null | no |

# Example:
```yaml
Pavise:
    spell-class: ".buff.ResistSpell"
    duration: 6
    toggle: false
    str-cast-self: "**Pavise**"
    str-fade: "&7**Pavise Over**"
    normal-damage-types:
        - ENTITY_ATTACK
    multiplier: 0.5
```
