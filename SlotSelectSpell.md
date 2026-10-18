[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/SlotSelectSpell.java)

```yml
spell-class: ".targeted.SlotSelectSpell"
```

# Description
This is a targeted spell that forces the target to select the slot configured by the options below.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `slot` | Hotbar slot to select. Can be an integer, or a string variable name. If a variable, the spell sets the selected slot to the target's value of that variable. | 0 | no |
| `ignore-slot-bounds` | If false, attempting a slot outside 0–8 logs a console error. Set to true to ignore that error. | false | no |
