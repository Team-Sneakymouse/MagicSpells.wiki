[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/ToastEffect.java)

```yml
effect: toast
```

# Description:

The advancement completion message "pops up like a toast".



# Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

Some of these options support dynamic values through [numeric](Expression#function) or [string](Expression#string) expressions.

| Option | Description | Type | Default | ConfigData |
|---|---|---|---|---|
| `text` | Text of the toast. | [Rich Text](Expression#rich-text) |  | yes |
| `frame` |  | [Frame](https://jd.papermc.io/paper/1.20/io/papermc/paper/advancement/AdvancementDisplay.Frame.html#enum-constant-summary) | `"task"` | yes |
| `icon` |  | [[Magic Item String]] | `"air"` | yes |
| `broadcast` | Determines whether the toast should be broadcast to all players. | Boolean | `false` | yes |
