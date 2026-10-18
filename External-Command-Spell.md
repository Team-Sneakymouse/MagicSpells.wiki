[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/ExternalCommandSpell.java)

```yml
spell-class: ".ExternalCommandSpell"
```

# Description
Spell executes the specified commands. Can be specified to execute as the caster, targeted player, or as the console. Supports up to 10 custom parameters that can be used in commands.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Spell Options:

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `command-to-block` | List of commands to be blocked. Leave out the first forward slash. The command is blocked if it starts with a listed item. |  | no |
| `command-to-execute` | List of commands to be executed. Leave out the first forward slash. Supports parameters specified [here](#parameters). |  | yes |
| `temporary-permissions` | A list of temporary permission nodes to grant for casting specific commands they won't have permissions to execute. Using `temporary-op` is easier though. |  | no |
| `command-delay` | The amount of delay in server ticks to execute the commands in `command-to-execute-later`. | 0 | no |
| `temporary-op` | Self-explanatory. It's almost instant so you don't have to worry about players using commands they are not supposed to while they are opped. | false | no |
| `block-chat-output` | Set to true to block chat output of specified commands. If you don't have ProtocolLib it will send `str-blocked-output` instead even if it's empty. *Note: This is broken in 1.19 and will be fixed in the Beta 13 release.* | false | no |
| `str-blocked-output` | A custom message. The option above describes when this message will be sent. Due to a limitation, it has to be sent even if it's an empty line. | "" | no |
| `require-player-target` | Self-explanatory. | false | no |
| `do-variable-replacement` | Lets you use `%var` and `%playervar` parameters in commands. | false | no |
| `execute-as-target-instead` | Executes specified commands as the targeted player if `require-player-target` is set to true. | false | no |
| `command-to-execute-later` | Works just like `command-to-execute` but the commands are executed after the delay specified in the `command-delay` option. For some reason, the `%var` and `%playervar` parameters don't work with this option. |  | yes |
| `execute-on-console-instead` | Self explanatory. | false | no |
| `use-target-variables-instead` | If `do-variable-replacement` and `require-player-target` is set to true, it will parse targeted player's variable values for the `%var` parameter. | false | no |
| `str-no-target` | Message sent when no player target is found and one is required. | No target found. | no |
| `str-cant-use-command` | String that gets sent when the player doesn't have permissions to execute specified commands. | &4You don't have permission to do that. | no |

## Parameters:

The commands can use these parameters to fill in certain values inside them. The parameters are ordered in the order they are replaced.

| Parameter | Description |
|---|---|
| `%arg:(indwx):(defaultValue)%` | This refers to string arguments passed in the cast command `/c (spell) (...args)`. |
| `%var:(varName):[optionalPrecision]%` | `optionalPrecision` refers to decimal precision, and it is optional. Rounda number with 0 precision. |
| `%playervar:(username):(varName):(optionalPrecision)%` |  |
| `%1`, `%2`, ..., `%(argsLength - 1)` | This refers to string arguments passed in the cast command `/c (spell) (...args)`. `argsLength` refers to number of arguments passed. |
| `%a` | Username of the caster. |
| `%t` | If `require-player-target` is true, it fills out the targeted player's username. |

# Example:
```yaml
console:
    spell-class: ".ExternalCommandSpell"
    execute-on-console-instead: true
    command-to-execute: ["say %a casted an External Command spell!"]
```
```yaml
version:
    spell-class: ".ExternalCommandSpell"
    temporary-op: true
    command-to-execute: [version MagicSpells]
    command-delay: 20
    command-to-execute-later: [version Effectlib]
```
```yaml
maxhp:
    # Set max health to a value with:
    # /c maxhp (number)
    spell-class: ".ExternalCommandSpell"
    temporary-op: true
    command-to-execute: ["ms variable modify meta_max_health %a =%1"]
```
```yml
tpToBed:
    spell-class: ".ExternalCommandSpell"
    incantations: ["/home bed"]
    temporary-op: true
    do-variable-replacement: true
    command-to-execute: ["minecraft:teleport %a %var:meta_bed_location_x:0% %var:meta_bed_location_y:0% %var:meta_bed_location_z:0%"]
    str-cast-self: "Teleported to bed location. If nothing happened, your bed location is not set and you should see an error in console."
```
