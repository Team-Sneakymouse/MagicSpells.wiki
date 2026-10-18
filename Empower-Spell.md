[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/EmpowerSpell.java)

```yml
spell-class: ".buff.EmpowerSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that increases the spell power of spells cast while it's active by a multiplier.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever a spell's power is modified.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `power-multiplier` | The amount to multiply spell power by. 1 means the spell power stays the same. | 1.5 | yes |
| `max-power-multiplier` | The maximum you can multiply your spell power to. Useful to prevent stacking. | 1.5 | yes |
| `power-affects-multiplier` | Whether spell power affects the multiplier. | true | yes |

This spell supports [[Spell Filter]] options (loaded via `getConfigSpellFilter()`).

# Example:
```yaml
Empower:
    spell-class: ".buff.EmpowerSpell"
    power-multiplier: 2.0
    max-power-multiplier: 4.0
    duration: 10
    str-cast-self: "You feel empowered."
    str-cast-others: "%a powers up!"
```
