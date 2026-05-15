[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/instant/ConjureFireworkSpell.java)

```yml
spell-class: ".instant.ConjureFireworkSpell"
```

# Description:

Spell conjures a firework formatted by the configuration.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `count` | Amount of fireworks. | 1 |
| `flight` | Flight duration. | 2 |
| `pickup-delay` | If add-to-inventory is set to false, this will determine the pickup delay in server ticks. | 0 |
| `gravity` | Defines whether the dropped item should float. | true |
| `add-to-inventory` | Defines if the firework should be dropped or spawned in the next free slot. | true |
| `firework-name` | Name of the firework. | "" |
| `firework-effects` | Effects applied to the firework. | null |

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
