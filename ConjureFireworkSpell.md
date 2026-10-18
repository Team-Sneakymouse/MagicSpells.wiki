[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ConjureFireworkSpell.java)

```yml
spell-class: ".instant.ConjureFireworkSpell"
```

# Description
Spell conjures a firework formatted by the configuration.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `count` | Amount of fireworks. | 1 | yes |
| `flight` | Flight duration. | 2 | yes |
| `pickup-delay` | If add-to-inventory is set to false, this will determine the pickup delay in server ticks. | 0 | yes |
| `gravity` | Defines whether the dropped item should float. | true | no |
| `add-to-inventory` | Defines if the firework should be dropped or spawned in the next free slot. | true | no |
| `firework-name` | Name of the firework. | `""` | no |
| `firework-effects` | Effects applied to the firework. Space-separated tokens per entry (type, trail, twinkle/flicker, hex colors). | null | no |

# Example:

```yml
fireworks:
    spell-class: ".instant.ConjureFireworkSpell"
    count: 10
    flight: 2
    gravity: true
    add-to-inventory: false
    pickup-delay: 200
    firework-name: "&2&lFireworks"
    firework-effects:
        - largeball FF0000,00FF00
```
