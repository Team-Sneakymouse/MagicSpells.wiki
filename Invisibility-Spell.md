[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/InvisibilitySpell.java)

```yml
spell-class: ".buff.InvisibilitySpell"
```

# Description
A buff spell that makes the player completely invisible to all entities.

# [Buff Uses:](Buff-Spell#uses)
The buff spell doesn't have **Uses**.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `mob-radius` | If any creature within this radius targets you, its target is cleared. | 30 | yes |
| `prevent-pickups` | Whether the caster is stopped from picking up items while invisible. | true | no |

# Example:
```yaml
Vanish:
    spell-class: ".buff.InvisibilitySpell"
    permission-name: assassin
    cooldown: 12
    cost:
        - mana 25
    use-cost:
        - mana 5
    use-cost-interval: 1
    str-cost: 25 mana, plus 5 mana per second
    toggle: true
    prevent-pickups: true
    cancel-on-give-damage: true
    cancel-on-take-damage: true
    cancel-on-logout: true
    cancel-on-spell-cast: true
    str-cast-self: "You vanish!"
    str-cast-others: "%a vanishes!"
    str-fade: "&7You are visible again."
```
