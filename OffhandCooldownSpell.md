[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/OffhandCooldownSpell.java)

```yml
spell-class: ".OffhandCooldownSpell"
```

# Description
Displays the cooldown of the configured spell on the item stack in the player's offhand slot.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `item` | The item is placed in the slot and used to display the cooldown. Can be in string format using the [[Cast Items]] format or a configuration section using the [[Magic Items]] format. | stone | no |
| `spell` | The spell to display the cooldown of. |  | no |

# Example:

```yml
offhandcooldown:
  spell-class: ".OffhandCooldownSpell"
  item: stone
  spell: prayer
```
