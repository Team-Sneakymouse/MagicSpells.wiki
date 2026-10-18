[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ModifyCooldownSpell.java)

```yml
spell-class: ".targeted.ModifyCooldownSpell"
```

# Description

A targeted spell that changes the cooldown of specified spells.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `seconds` | Amount of seconds to remove from cooldowns. This applies before the multiplier is used. | `1` | yes |
| `multiplier` | A number to multiply the cooldown by. Accepts decimal inputs. Applied after the seconds have been removed from the cooldown. | `1` | yes |
| `power-affects-seconds` | Whether spell power multiplies `seconds`. | `true` | yes |
| `power-affects-multiplier` | Whether spell power multiplies `multiplier`. | `true` | yes |

This spell uses [[Spell Filter]] options (`spells`, `denied-spells`, `spell-tags`, `denied-spell-tags`).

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
