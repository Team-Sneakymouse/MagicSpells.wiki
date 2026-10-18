[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/HealSpell.java)

```yml
spell-class: ".targeted.HealSpell"
```

# Description
Targeted Spell that heals the target.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `heal-amount` | Defines the amount of health to heal. | `10` | yes |
| `heal-percent` | Defines the percentage of health to heal. | `0` | yes |
| `check-plugins` | Defines if the spell should emit events for other plugins to check. | `true` | no |
| `cancel-if-full` | Defines if the spell should heal even if full health. | `true` | no |
| `power-affects-heal-amount` | Whether spell power multiplies `heal-amount`. | `true` | yes |
| `str-max-health` | Defines a message to be sent if the target is at max health. | %t is already at max health. | no |

# Example:

```yaml
heal: 
    spell-class: ".targeted.HealSpell"
    name: heal
    range: 12
    cooldown: 9
    cast-item: stick
    can-target: players,wolf,cat
    heal-amount: 5
    cancel-if-full: true
    str-cast-self: "You have healed %t."
    str-cast-target: "%a has healed you."
    str-no-target: "No target to heal."
    str-max-health: "%t is already at max health."
```
