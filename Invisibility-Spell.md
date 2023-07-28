[Source Code](https://github.com/MomoPewpew/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/InvisibilitySpell.java)

```yml
spell-class: ".buff.InvisibilitySpell"
```

# Targeting:
This spell can only be cast by/on players.

# Description:
A buff spell that makes the player completely invisible to all entities.

# [Buff Uses:](Buff-Spell#uses)
The buff spell doesn't have **Uses**.

# Configuration:
| Option | Description | Default Value |
|---|---|---|
| `prevent-pickups` | Stop the caster from picking up any items while vanishing. | true |
| `mob-radius` | If any creature is within the radius and targets you, its target is set to null | true |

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
