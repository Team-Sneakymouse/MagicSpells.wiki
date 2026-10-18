[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/SpellbookSpell.java)

```yml
spell-class: ".command.SpellbookSpell"
```

# Description
Creates a world spellbook on a targeted block (default bookshelf). Looking at the block and casting `/cast spellbook <spell> [uses]` stores the spell there; other players can learn it by interacting with the bookcase.

Uses remaining are tracked per book. Advanced permission is required to destroy spellbook blocks; op can reload stored books.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `spellbook-block` | Block material that can hold a spellbook. | bookshelf | no |
| `default-uses` | Default learn uses when not specified. `-1` means unlimited. | -1 | no |
| `destroy-when-used-up` | Whether the spellbook is destroyed when uses run out. | false | no |
| `str-usage` | Usage message. | Usage: /cast spellbook <spell> [uses] | no |
| `str-no-spell` | Message when the spell is unknown/not known. | You do not know a spell by that name. | no |
| `str-learned` | Message when a player learns from the book. `%s` = spell. | You have learned the %s spell! | no |
| `str-no-target` | Message when the caster is not targeting a valid spellbook block. | You must target a bookcase to create a spellbook. | no |
| `str-cant-teach` | Message when the caster cannot create a book for that spell. | You can't create a spellbook with that spell. | no |
| `str-cant-learn` | Message when the player cannot learn the book's spell. | You cannot learn the spell in this spellbook. | no |
| `str-learn-error` | Optional extra error message on failed learn. | "" | no |
| `str-cant-destroy` | Message when breaking a spellbook block is denied. | You cannot destroy a bookcase with a spellbook. | no |
| `str-has-spellbook` | Message when the targeted block already has a spellbook. | That bookcase already has a spellbook. | no |
| `str-already-known` | Message when the learner already knows the spell. `%s` = spell. | You already know the %s spell. | no |

# Example:

```yml
spellbook:
    spell-class: ".command.SpellbookSpell"
    spellbook-block: bookshelf
    default-uses: -1
```
