[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/TeachSpell.java)

```yml
spell-class: ".command.TeachSpell"
```

# Description
Teaches a spell to another player. Usage: `/cast teach <target> <spell>`. Also supports console casting.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `require-known-spell` | If true, the teacher must know the spell (unless teaching rules allow otherwise via teach perms). | true | no |
| `str-usage` | Usage message. | Usage: /cast teach <target> <spell> | no |
| `str-no-spell` | Message when the spell is invalid/not known. | You do not know a spell by that name. | no |
| `str-no-target` | Message when the target player is not found. | No such player. | no |
| `str-cant-teach` | Message when the caster cannot teach that spell. | You can't teach that spell. | no |
| `str-cant-learn` | Message when the target cannot learn that spell. | That person cannot learn that spell. | no |
| `str-cast-target` | Message to the learner. `%a` = teacher, `%s` = spell. | %a has taught you the %s spell. | no |
| `str-already-known` | Message when the target already knows the spell. | That person already knows that spell. | no |

# Example:

```yml
teach:
    spell-class: ".command.TeachSpell"
    require-known-spell: true
```
