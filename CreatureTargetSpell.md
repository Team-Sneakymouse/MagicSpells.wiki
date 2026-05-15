[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/CreatureTargetSpell.java)

```yml
spell-class: ".targeted.CreatureTargetSpell"
```

# Description

Targeted spell - If the caster is a mob it will cast a `spell` on the mob's current target.

# Spell Example:

```yaml
mythicmob-ability1:
    spell-class: ".targeted.CreatureTargetSpell"
    spell: combust

combust:
    spell-class: ".targeted.CombustSpell"
    range: 20
    fire-ticks: 100
    fire-tick-damage: 1
    prevent-immunity: true
    target-players: true
```
