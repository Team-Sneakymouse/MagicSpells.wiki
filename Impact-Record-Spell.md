[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/ImpactRecordSpell.java)

```yml
spell-class: ".buff.ImpactRecordSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
While active, the spell saves the internal spell name of spells that the entity gets targeted by in a string variable.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the entity is targeted.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `variable-name` | Name of the string variable that stores the internal name of the recorded spell. | null | no |
| `record-cancelled` | Whether cancelled spell target events should still be recorded. | false | no |
| `filter` | [[Spell Filter]] section controlling which spells are recorded. | (empty filter) | no |

# Example:
```yml
variables:
    recordedSpell:
        type: playerstring

record:
    spell-class: ".buff.ImpactRecordSpell"
    duration: 100
    variable-name: recordedSpell
    filter:
        denied-spell-tags:
            - NotRecordable
```
