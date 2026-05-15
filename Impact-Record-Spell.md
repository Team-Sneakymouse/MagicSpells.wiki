[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/buff/ImpactRecordSpell.java)

```yml
spell-class: ".buff.ImpactRecordSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description:
While active, the spell saves the internal spell name of spells that the entity gets targeted by in a string variable.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the entity is targeted.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `variable-name` | Name of the variable | "" |
| `record-cancelled` | Whether the record should be cancelled | false |
|| This spell supports [[Spell Filter]] options **defined under a `filter` configuration section**. ||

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
