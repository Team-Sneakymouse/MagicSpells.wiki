[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/TomeSpell.java)

```yml
spell-class: ".command.TomeSpell"
```

# Description
Writes a learnable spell into a held written book (tome). Usage while holding a written book: `/cast tome <spell> [uses]`. Reading/interacting with the tome can teach the spell and consume uses.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `consume-book` | Whether the book is consumed when learning depletes it. | false | no |
| `allow-overwrite` | Whether an existing tome spell can be overwritten. | false | no |
| `require-teach-perm` | Whether creating a tome requires teach permission for that spell. | true | no |
| `cancel-read-on-learn` | Whether the normal book-read is cancelled when learning from the tome. | true | no |
| `max-uses` | Maximum uses that can be set on a tome. | 5 | no |
| `default-uses` | Default uses when not specified. `-1` means unlimited. | -1 | no |
| `str-usage` | Usage message. Default includes this spell's configured name. | Usage: While holding a written book, /cast <name> <spell> [uses] | no |
| `str-no-book` | Message when not holding a written book. | You must be holding a written book. | no |
| `str-no-spell` | Message when the spell is unknown/not known. | You do not know a spell with that name. | no |
| `str-learned` | Message when learning succeeds. `%s` = spell. | You have learned the %s spell. | no |
| `str-cant-learn` | Message when the reader cannot learn the tome's spell. | You cannot learn the spell in this tome. | no |
| `str-cant-teach` | Message when the caster cannot create a tome for that spell. | You cannot create a tome with that spell. | no |
| `str-already-known` | Message when the reader already knows the spell. `%s` = spell. | You already know the %s spell. | no |
| `str-already-has-spell` | Message when the book already contains a spell and overwrite is disallowed. | That book already contains a spell. | no |

# Example:

```yml
tome:
    spell-class: ".command.TomeSpell"
    default-uses: -1
    max-uses: 5
```
