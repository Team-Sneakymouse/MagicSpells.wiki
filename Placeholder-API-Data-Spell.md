[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/ext/PlaceholderAPIDataSpell.java)

```yml
spell-class: ".targeted.ext.PlaceholderAPIDataSpell"
```

# Description:

Requires [PlaceholderAPI](https://www.spigotmc.org/resources/placeholderapi.6245/) plugin. When used it will save the value of any placeholder supported by the PlaceholderAPI plugin to a playerstring type variable. Most up to date [list of placeholders](https://github.com/help-chat/PlaceholderAPI/wiki/Placeholders).

# Options:

| Options | Description |
|---|---|
| `variable-name` | Variable of playerstring type to save the placeholder value to. |
| `placeholderapi-template` | The placeholder to save to the playerstring variable. This supports bracket placeholders and variable replacement. [List of placeholders.](https://github.com/help-chat/PlaceholderAPI/wiki/Placeholders). |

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
