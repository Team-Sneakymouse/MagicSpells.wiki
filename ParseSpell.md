[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ParseSpell.java)

```yml
spell-class: ".targeted.ParseSpell"
```

# Description
This spell is used to edit a string variable.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `operation` | Valid operations: [`translate`](#translate) ([`normal`](#translate)), [`difference`](#difference), [`append`](#append), and [`regex`](#regex) ([`regexp`](#regex)). | `normal` | no |
| `parse-to` | Value used by translate/append/regex (replacement text, append string, etc.). Meaning depends on `operation`. | `""` | no |
| `expected-value` | Expected/match value depending on `operation` (literal, `"any"` wildcard, or regex). | `""` | no |
| `parse-to-variable` | Variable to store the result in after the operation is complete. | `""` | no |
| `variable-to-parse` | Variable whose value is read for the operation. | `""` | no |
| `first-variable` | First variable for the difference operation. | `""` | no |
| `second-variable` | Second variable for the difference operation. | `""` | no |

## Translate:
This mode changes the variable value to a new value if the `expected-value` matches the current value of `variable-to-parse`.
| Option | Description |
|---|---|
| `variable-to-parse` | Variable to check. |
| `expected-value` | A string, but "any" can be used as a wildcard. |

## Difference:
This mode checks the difference between two variables and stores the result.
| Option | Description |
|---|---|
| `first-variable` | First variable to check against. |
| `second-variable` | Second. |

## Append:
This mode first checks if the `expected-value` matches the current value of `variable-to-parse`. If it does, it appends `parse-to` onto the value of `variable-to-parse`, and stores this new value string.
| Option | Description |
|---|---|
| `expected-value` | A string, but "any" can be used as a wildcard. |
| `variable-to-parse` | Variable to check. |
| `parse-to` | The value to append. |

## Regex:
This mode can store returned matched text or do text replacement.
| Option | Description |
|---|---|
| `variable-to-parse` | Variable value to match or perform replacements on. |
| `expected-value` | A regex object (in string format). Use this for help: https://regexr.com/ |
| `parse-to` | If this value is specified, it will be used as the replacement text for the first thing that is matched. If it's empty, the result will instead be all the matched text. |

## Example of the "normal" operation:
```yml
parse:
    spell-class: ".targeted.ParseSpell"
    target-self: true
    # operation - normal (default)
    variable-to-parse: Greeting
    expected-value:  Hello
    parse-to-variable: Greeting
    parse-to: Goodbye
```
