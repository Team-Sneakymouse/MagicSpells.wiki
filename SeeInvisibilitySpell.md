[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/buff/SeeInvisibilitySpell.java)

```yml
spell-class: ".buff.SeeInvisibilitySpell"
```

# Description:
A buff spell that makes you immune to Invisibility Spells.

# [Buff Uses:](Buff-Spell#uses)
* Buff spell doesn't have **Uses**.

# Configuration:
| Option | Description | Default Value |
|---|---|---|
| `invisibility-spells` | The names of all Invisibility Spells that this spell counters. If left blanc, it will counter all of them. | null |

# Example:
```yaml
SeeInvisibility:
    spell-class: ".buff.SeeInvisibilitySpell"
    cooldown: 300
    duration: 60
    invisibility-spells:
        - Vanish
```
