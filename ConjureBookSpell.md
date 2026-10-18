[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ConjureBookSpell.java)

```yml
spell-class: ".instant.ConjureBookSpell"
```

# Description
Spell conjures a book formatted by the configuration.

**Note:** Books conjured via the ConjureBookSpell can now make use of the MiniMessage format in regards to their `title` , `author` , and `pages`. Documentation about the MiniMessage format can be found [here](https://docs.adventure.kyori.net/minimessage/)!

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `open-instead` | Whether the book should be opened when the spell is cast. If this option is set to `true`, the book will not be added to the caster's inventory or dropped. | false | no |
| `pickup-delay` | If add-to-inventory is set to false, this will determine the pickup delay in server ticks. | 0 | yes |
| `gravity` | Defines whether the dropped item should float. | true | no |
| `add-to-inventory` | Defines if the book should be dropped or spawned in the next free slot. | true | no |
| `title` | Title of the book. | Book | no |
| `author` | Author of the book. | Steve | no |
| `pages` | String list of page contents. Supports color codes / MiniMessage. | `[]` | no |
| `lore` | Item lore. Supports color codes. | `[]` | no |

# Example:

```yml
book:
    spell-class: ".instant.ConjureBookSpell"
    add-to-inventory: false
    pickup-delay: 100
    title: "Book of Magic"
    author: "nisovin"
    pages: ["&9Looks like...","&9You were fooled &4{{disp}}&9."]
    effects:
      cloud:
        position: special
        effect: particlecloud
        particle-name: endRod
        radius: 2
        radius-per-tick: 0.01
        duration: 100
        y-offset: 0.2
```
