[Source Code](https://github.com/TheComputerGeek2/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/ToastEffect.java)

```yml
effect: toast
```

# Description:

The advancement completion message "pops up like a toast".



# Configuration:

Some of these options support dynamic values through [numeric](Expression#function) or [string](Expression#string) expressions.

| Option | Description | Type | Default | Supports expressions |
|:-------|:------------|:----:|:-------:|:--------------------:|
| `text` | Text of the toast. | [Rich Text](Expression#rich-text) |  | `true` |
| `frame` |  | [Frame](https://jd.papermc.io/paper/1.20/io/papermc/paper/advancement/AdvancementDisplay.Frame.html#enum-constant-summary) | `"task"` | `true` |
| `icon` |  | [[Magic Item String]] | `"air"` | `false` |
| `broadcast` | Determines whether the toast should be broadcast to all players. | Boolean | `false` | `true` |
