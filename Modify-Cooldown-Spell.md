[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/ModifyCooldownSpell.java)

```yml
spell-class: ".targeted.ModifyCooldownSpell"
```

# Description

A targeted spell that changes the cooldown of specified spells. 

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `seconds` | Amount of seconds to remove from cooldowns. This applies before the multiplier is used. | 1 |
| `multiplier` | A number to multiply the cooldown by. Accepts decimal inputs. Applied after the seconds have been removed from the cooldown. | 0 |
|  | This spell depends on the [[Spell Filter]] options. |  |

# Example:

```yaml
ModifyCooldown:
    spell-class: ".targeted.ModifyCooldownSpell"
    seconds: 5
    multiplier: 0.3
    spells:
        - Silence
        - Disarm
        - Cleanse
```
