[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/ClaritySpell.java)

```yml
spell-class: ".buff.ClaritySpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that modifies the reagent cost of spells cast while it's active.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever a spell is cast with the buff active.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `multiplier` | A number to multiply spell costs by. If you want to reduce spell costs, this number should be less than 1. | 0.5 | yes |
| `power-affects-multiplier` | Whether spell power affects the multiplier. | true | yes |

This spell supports [[Spell Filter]] options (loaded via `getConfigSpellFilter()`).

# Example:
```yaml
Clarity:
    spell-class: ".buff.ClaritySpell"
    multiplier: 0.5
    duration: 60
```
