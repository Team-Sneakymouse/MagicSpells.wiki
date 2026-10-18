[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/ListSpell.java)

```yml
spell-class: ".command.ListSpell"
```

# Description
Lists spells the caster knows (or another player's spells with the advanced list permission). Passive spells and hidden entries are omitted according to the options below.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `spells-to-hide` | Internal names of spells to omit from the list. | null | no |
| `reload-granted-spells` | Whether to refresh always-granted spells before listing. | true | no |
| `only-show-castable-spells` | If true, only spells the spellbook can currently cast are listed. | false | no |
| `str-prefix` | Prefix before the comma-separated spell names. | Known spells: | no |
| `str-no-spells` | Message when the spellbook is empty. | You do not know any spells. | no |
| `filter` | Optional [[Spell Filter]] section limiting which known spells appear. | (none) | no |

# Example:

```yml
list:
    spell-class: ".command.ListSpell"
    only-show-castable-spells: false
    str-prefix: "Known spells:"
```
