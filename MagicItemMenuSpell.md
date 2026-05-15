[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/MagicItemMenuSpell.java)

```yml
spell-class: ".MagicItemMenuSpell"
```

# Description:

This spell opens a menu with every Magic Item currently in MagicSpells.

# Configuration Options:

| Options | Description | Default Value |
|---|---|---|
| `title` | Supports color codes, variable replacement, and replaces `%a` with caster's username. |  |
| `delay` | Delay in server ticks. | 0 |
| `stay-open` | When a player is selected in the menu, this defines if the menu should close. | false |
| `back-item` | The material that is used for the Back button. | red_wool|
| `previous-page-item` | The material that is used for the Previous Page button. | green_wool|
| `next-page-item` | The material that is used for the NextPage button. | green_wool|
# Examples:

```yml
items:
    spell-class: ".MagicItemMenuSpell"
    target-self: true
```
