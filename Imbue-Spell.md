[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/ImbueSpell.java)

```yml
spell-class: ".command.ImbueSpell"
```

# Description
Imbues the held item with a spell so left/right-click can cast it a limited number of times. Usage: `/cast imbue <spell> [uses]`.

Requires the held material to be listed in `allowed-items`. Advanced permission can override use-count limits when specifying uses is otherwise disallowed.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `allowed-items` | List of material names that may be imbued. Required for imbuing to succeed. | null | no |
| `max-uses` | Maximum uses that can be set on an imbued item. | 10 | no |
| `default-uses` | Uses applied when the caster does not specify a use count. | 5 | no |
| `str-usage` | Usage message. | Usage: /cast imbue <spell> [uses] | no |
| `str-item-name` | Optional display name for the imbued item. `%s` = spell, `%u` = uses. | "" | no |
| `str-item-lore` | Lore line written on the imbued item. `%s` = spell, `%u` = uses. | Imbued: %s | no |
| `str-cant-imbue-item` | Message when the held item type is not allowed. | You can't imbue that item. | no |
| `str-cant-imbue-spell` | Message when the spell cannot be imbued. | You can't imbue that spell. | no |
| `consume-item` | If true, the imbued item is removed from the main hand when its uses are depleted. | false | no |
| `left-click-cast` | Whether left-click casts the imbued spell. | true | no |
| `right-click-cast` | Whether right-click casts the imbued spell. | false | no |
| `allow-specify-uses` | Whether the caster may pass a custom use count in the cast args. | true | no |
| `require-teach-perm` | Whether the caster must be allowed to teach the spell to imbue it. | true | no |
| `charge-reagents-for-spell-per-use` | Whether creating the imbue charges the imbued spell's reagents multiplied by uses. | true | no |

# Example:

```yml
imbue:
    spell-class: ".command.ImbueSpell"
    allowed-items:
        - stick
        - blaze_rod
    default-uses: 5
    max-uses: 10
```
