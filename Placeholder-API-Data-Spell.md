[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ext/PlaceholderAPIDataSpell.java)

```yml
spell-class: ".targeted.ext.PlaceholderAPIDataSpell"
```

# Description
Requires [PlaceholderAPI](https://www.spigotmc.org/resources/placeholderapi.6245/) plugin. When used it will save the value of any placeholder supported by the PlaceholderAPI plugin to a playerstring type variable. Most up to date [list of placeholders](https://github.com/help-chat/PlaceholderAPI/wiki/Placeholders).

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `variable-name` | Variable of playerstring type to save the placeholder value to. | `null` | no |
| `placeholderapi-template` | The placeholder to save to the playerstring variable. Supports bracket placeholders and variable replacement. [List of placeholders.](https://github.com/help-chat/PlaceholderAPI/wiki/Placeholders). | `An admin forgot to set placeholderapi-template` | no |
| `use-target-variables` | If `true`, MagicSpells variable replacement treats the target as the primary player (caster/target swapped for `%var%` resolution). | `true` | no |
| `set-target-variable` | If `true`, writes the result to the target's variable; otherwise to the caster's. | `false` | no |
| `set-target-placeholders` | If `true`, PlaceholderAPI placeholders resolve against the target; otherwise against the caster. | `true` | no |

# Examples:

```yaml
# Requires the Server PlaceholderAPI expansion.
# Type /tps to use.
variables:
    String:
        type: playerstring

tps:
    spell-class: ".targeted.ext.PlaceholderAPIDataSpell"
    incantations: ["/tps"]
    target-self: true
    variable-name: String
    placeholderapi-template: "%server_tps%"
    str-cast-self: "TPS&f: &b%var:String%"
```
