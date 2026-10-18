[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/VariableCastSpell.java)

```yml
spell-class: ".instant.VariableCastSpell"
```

# Description
Casts a spell saved to the variable's name.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `variable-name` | Name of the variable. | null | no |
| `str-doesnt-contain-spell` | Message sent to the caster when the variable-name doesn't contain a valid spell. | You do not have a valid spell in memory | no |

# Example:

```yaml
variablecast:
    spell-class: ".instant.VariableCastSpell"
    variable-name: spell_variable
    str-doesnt-contain-spell: "You currently dont have any stored spell."
```
