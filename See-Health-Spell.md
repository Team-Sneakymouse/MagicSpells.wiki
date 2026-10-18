[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/SeeHealthSpell.java)

```yml
spell-class: ".buff.SeeHealthSpell"
```

# Targeting:
This spell can only be cast by/on players.

# Description
A buff spell that allows players to see their target's health bar.

# [Buff Uses:](Buff-Spell#uses)
* Buff spell doesn't have **Uses**.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `bar-size` | Size of the health bar. | 20 | yes |
| `update-interval` | Interval between bar updates, in ticks. | 5 | no |
| `symbol` | Symbol used to create the bar. | `=` | no |

# Example:
```yaml
SeeHealth:
    spell-class: ".buff.SeeHealthSpell"
    cooldown: 300
    duration: 60
    symbol: "="
    bar-size: 20
    update-interval: 5
    str-fade: You cant see health bars anymore.
```
