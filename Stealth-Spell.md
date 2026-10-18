[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/StealthSpell.java)

```yml
spell-class: ".buff.StealthSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that prevents the entity from being targeted by other entities. This refers to aggressive entities, not spell targeting.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever an aggressive entity targets the entity.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
This buff spell has no individual options (no `getConfig*` / `getConfigData*` keys on `StealthSpell`).

# Example:
```yaml
stealth:
    spell-class: ".buff.StealthSpell"
    name: stealth
    description: Become invisible to monsters.
    cast-item: bone
    cooldown: 60
    duration: 20
    cost:
        - mana 15
    str-cost: 15 mana
    str-cast-self: You become invisible to monsters.
    str-fade: You are no longer invisible to monsters.
```
