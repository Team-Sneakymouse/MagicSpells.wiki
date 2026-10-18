[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/SeeInvisibilitySpell.java)

```yml
spell-class: ".buff.SeeInvisibilitySpell"
```

# Description
A buff spell that makes you immune to Invisibility Spells.

# [Buff Uses:](Buff-Spell#uses)
* Buff spell doesn't have **Uses**.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `invisibility-spells` | Internal names of [[Invisibility-Spell]] instances this counters. If null/empty, counters all invisibility spells. | null | no |

# Example:
```yaml
SeeInvisibility:
    spell-class: ".buff.SeeInvisibilitySpell"
    cooldown: 300
    duration: 60
    invisibility-spells:
        - Vanish
```
