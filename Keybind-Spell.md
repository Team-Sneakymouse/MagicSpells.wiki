[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/KeybindSpell.java)

```yml
spell-class: ".command.KeybindSpell"
```

# Description
Binds spells to hotbar slots for wand-style casting. Hold an empty hand on a slot and cast with a spell name to keybind it; use `clear` / `clearall` to remove binds. Keybinds are stored under `plugins/MagicSpells/spellbooks/keybinds-<player>.txt`.

Selecting a keybound slot while holding the wand item (or interacting) casts the bound spell.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `wand-item` | Magic item / material string for the wand used to cast keybound spells. | blaze_rod | no |
| `default-spell-icon` | Magic item / material string shown as the hotbar icon for a keybound spell. | redstone | no |

# Example:

```yml
keybind:
    spell-class: ".command.KeybindSpell"
    wand-item: blaze_rod
    default-spell-icon: redstone
```
