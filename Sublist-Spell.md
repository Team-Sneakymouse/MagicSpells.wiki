[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/SublistSpell.java)

```yml
spell-class: ".command.SublistSpell"
```

# Description
Like [[List Spell]], but can restrict the listing to an explicit show/hide set of spell internal names. With the advanced list permission, can list another player's spells.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `spells-to-hide` | Internal names always omitted from the list. | null | no |
| `spells-to-show` | If set, only these internal names are eligible to appear (still must be known). | null | no |
| `reload-granted-spells` | Whether to refresh always-granted spells before listing. | true | no |
| `only-show-castable-spells` | If true, only spells the spellbook can currently cast are listed. | false | no |
| `str-prefix` | Prefix before the comma-separated spell names. | Known spells: | no |
| `str-no-spells` | Message when there is nothing to list. | You do not know any spells. | no |

# Example:

```yml
sublist:
    spell-class: ".command.SublistSpell"
    spells-to-show:
        - blink
        - heal
```
