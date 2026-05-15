[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/HealSpell.java)

```yml
spell-class: ".targeted.HealSpell"
```

# Description:

Targeted Spell that heals the target.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `heal-amount` | Defines the amount of health to heal. | `10` |
| `heal-percent` | Defines the percentage of health to heal. | `0` |
| `check-plugins` | Defines if the spell should emit events for other plugins to check. | `true` |
| `cancel-if-full` | Defines if the spell should heal even if full health. | `true` |
| `str-max-health` | Defines a message to be sent if the target is at max health. | %t is already at max health. |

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
