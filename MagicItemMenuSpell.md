[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/MagicItemMenuSpell.java)

```yml
spell-class: ".MagicItemMenuSpell"
```

# Description
This spell opens a menu with every Magic Item currently in MagicSpells.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `title` | Supports color codes, variable replacement, and replaces `%a` with caster's username. | `ItemMenuSpell '<internalName>'` | no |
| `delay` | Delay in server ticks. | 0 | no |
| `stay-open` | When a player is selected in the menu, this defines if the menu should close. | false | no |
| `back-item` | The material/magic item used for the Back button. | red wool "Back" | no |
| `previous-page-item` | The material/magic item used for the Previous Page button. | green wool "Previous Page" | no |
| `next-page-item` | The material/magic item used for the Next Page button. | green wool "Next Page" | no |

# Examples:

```yml
items:
    spell-class: ".MagicItemMenuSpell"
    target-self: true
```
