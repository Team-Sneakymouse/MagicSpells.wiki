[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/ReflectSpell.java)

```yml
spell-class: ".buff.ReflectSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that allows the entity to reflect spells.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever a spell targets the entity.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `shield-breakers` | List of spell names which ignore / break the reflect shield. | `[]` | no |
| `delayed-reflection-spells` | List of spells handled via delayed reflection. | `[]` | no |
| `reflected-spell-power-multiplier` | Power multiplier for the reflected spell. | 1 | yes |
| `spell-power-affects-reflected-power` | Whether spell power should affect reflected spell power. | false | no |
| `delayed-reflection-spells-use-payload-shield-breaker` | Whether delayed reflection spells use the payload shield-breaker check. | true | no |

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
