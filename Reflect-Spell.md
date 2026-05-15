[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/buff/ReflectSpell.java)

```yml
spell-class: ".buff.ReflectSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description:
A buff spell that allows the entity to reflect spells.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever a spell targets the entity.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `shield-breakers` | List of spells which ignore the spell | null |
| `delayed-reflection-spells` | List of spells | null |
| `reflected-spell-power-multiplier` | Power multiplier for the reflected spell | 1 |
| `spell-power-affects-reflected-power` | Whether spell power should affect reflected spell power | false |
| `delayed-reflection-spells-use-payload-shield-breaker` |  | true |

# Example:
```yaml
reflect:
    spell-class: ".buff.ReflectSpell"
    name: reflect
    spell-icon: glass_pane
    description: Reflect spells cast at you.
    cooldown: 30
    num-uses: 3
    cost:
        - mana 30
    use-cost:
        - mana 20
    use-cost-interval: 1
    str-cost: 30 mana, plus 20 mana per spell reflected
    str-cast-self: You feel a magical barrier surround you.
    str-cast-others: A magical barrier surrounds %a.
    str-fade: Your magical barrier fades.
```
