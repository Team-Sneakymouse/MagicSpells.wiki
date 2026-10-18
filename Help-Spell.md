[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/HelpSpell.java)

```yml
spell-class: ".command.HelpSpell"
```

# Description
Shows description and cost text for a spell. Usage: `/cast help <spell name>`.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `require-known-spell` | If true, the caster must already know the spell to view its help. | true | no |
| `str-usage` | Usage message when no spell is specified. Default includes this spell's configured name. | Usage: /cast <name> <spell> | no |
| `str-no-spell` | Message when the spell is unknown or not known (when required). | You do not know a spell by that name. | no |
| `str-desc-line` | Description line. `%s` = spell name, `%d` = description. | %s - %d | no |
| `str-cost-line` | Cost line when the spell has a cost string. `%c` = cost. | Cost: %c | no |

# Example:

```yml
help:
    spell-class: ".command.HelpSpell"
    require-known-spell: true
```
