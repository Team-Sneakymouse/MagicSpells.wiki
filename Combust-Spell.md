[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/CombustSpell.java)

```yml
spell-class: ".targeted.CombustSpell"
```

# Description
A targeted spell that sets the target on fire.
Spell Power affects the fire duration (the fire-ticks option).

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `fire-ticks` | How long the target should burn (in ticks). | `100` | yes |
| `fire-tick-damage` | Damage dealt each fire damage tick. | `1` | yes |
| `check-plugins` | Whether to check other plugins for PvP restrictions. | `true` | yes |
| `prevent-immunity` | If `true`, skips the temporary damage immunity players normally get after taking damage. | `true` | yes |
| `power-affects-fire-ticks` | Whether spell power multiplies `fire-ticks`. | `true` | yes |
| `power-affects-fire-tick-damage` | Whether spell power multiplies `fire-tick-damage`. | `true` | yes |

# Example:

```yaml
combust:
    spell-class: ".targeted.CombustSpell"
    name: combust
    cooldown: 10
    range: 20
    fire-ticks: 100
    fire-tick-damage: 1
    prevent-immunity: true
    target-players: true
    check-plugins: true
    str-no-target: No target found.
```
