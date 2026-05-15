[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/buff/EmpowerSpell.java)

```yml
spell-class: ".buff.EmpowerSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description:
A buff spell that increases the spell power of spells cast while it's active by a multiplier.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever a spell's power is modified.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `power-multiplier` | The amount to multiply spell power by. 1 means the spell power stays the same. | 1.5 |
| `max-power-multiplier` | The maximum you can multiply your spell power to. Useful to prevent stacking. | 1.5 |
| `power-affects-multiplier` | Self-explanatory. | true |
|| This spell supports [[Spell Filter]] options. ||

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
