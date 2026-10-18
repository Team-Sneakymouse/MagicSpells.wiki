[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/FlightPathSpell.java)

```yml
spell-class: ".instant.FlightPathSpell"
```

# Description
Instant spell. A spell that makes the player mount an entity and travels to the specified location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `speed` | The speed you travel at. | 1.5 | yes |
| `x` | The x position to travel to. | 0 | yes |
| `z` | The z position to travel to. | 0 | yes |
| `interval` | Interval between traveling. | 5 | yes |
| `cruising-altitude` | The height the caster will fly to before flying toward the target position. | 150 | yes |

# Example:

```yaml
flightpath:
    spell-class: ".instant.FlightPathSpell"
    name: Flightpath
    cast-item: stick
    cooldown: 20
    x: 0 
    z: 0
    cruising-altitude: 150 
    speed: 1.5 
```
