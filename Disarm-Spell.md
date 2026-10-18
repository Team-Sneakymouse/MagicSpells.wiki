[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/DisarmSpell.java)

```yml
spell-class: ".targeted.DisarmSpell"
```

# Description
Targeted spell that removes the target's held item.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `disarmable-items` | Items disarmable via this spell ([[Cast Items]] format). Omit to allow all items. | `null` | no |
| `dont-drop` | If `true`, the item vanishes and later reappears in the slot. If `false`, it drops on the ground. | `false` | no |
| `prevent-theft` | If `true`, only the targeted player can pick up the dropped item. | `true` | no |
| `disarm-duration` | Disarm duration in ticks. If `dont-drop` is `false`, also blocks pickup by the target for this duration. | `100` | yes |
| `str-invalid-item` | Message to the caster when the held item cannot be disarmed. | `Your target could not be disarmed.` | no |

# Example:

```yml
Disarm:
    spell-class: ".targeted.DisarmSpell"
    cooldown: 15
    disarm-duration: 100
    dont-drop: true
    prevent-theft: true
    range: 10
    cost:
        - mana 40
    str-cost: 40 mana
    str-no-target: "No target."
    str-invalid-item: "Your target could not be disarmed."
    str-cast-self: "You disarmed %t."
    str-cast-target: "%a disarms you."
    disarmable-items:
        - blaze_rod
        - stick
        - book
        - bone
        - wood_sword
        - wood_pickaxe
        - golden_apple
        - pumpkin_seeds
```
