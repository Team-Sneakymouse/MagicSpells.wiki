[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/SpellHasteSpell.java)

```yml
spell-class: ".buff.SpellHasteSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that changes cooldown and cast times.

# [Buff Uses:](Buff-Spell#uses)
* Buff spell doesn't have **Uses**.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `cast-time-mod-amt` | As a percentage, the amount to change the cast time. A negative number reduces the cast time, while a positive number will increase it. | -25 | yes |
| `cooldown-mod-amt` | The amount to change the cooldown by, as a percentage. A negative number reduces the cooldown, while a positive number will increase it. | -25 | yes |
| `power-affects-cast-time-mod-amt` | Whether spell power affects `cast-time-mod-amt`. | true | yes |
| `power-affects-cooldown-mod-amt` | Whether spell power affects `cooldown-mod-amt`. | true | yes |

This spell supports [[Spell Filter]] options (loaded via `getConfigSpellFilter()`).

> This is **SpellHasteSpell** (cast time / cooldown). For sprint speed see [[Haste-Spell]].

# Example:
```yaml
SpellHaste:
      spell-class: ".buff.SpellHasteSpell"
      cooldown: 60
      duration: 15
      cast-time-mod-amt: -50
      cooldown-mod-amt: -50
      cost:
        - 331 3
      str-cost: 3 redstone dust
      str-cast-self: Your mind quickens, allowing you to cast faster!
      str-fade: Your mind slows again.
```
