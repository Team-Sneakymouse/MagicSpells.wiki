[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/EntitySelectSpell.java)

```yml
spell-class: ".targeted.EntitySelectSpell"
```

# Description:

Stores the looked-at (targeted) living entity for the caster for later retrieval by other code/API (`getTarget`). The selection is cleared when the player quits or the spell turns off.

This class defines no exclusive YAML options beyond shared targeted-spell settings.

# Configuration:

This spell has no exclusive configuration options. Shared options are documented on [[Spell Configuration]] and [[Spell Effects]].

# Example:

```yml
entityselect:
    spell-class: ".targeted.EntitySelectSpell"
    range: 20
    str-cast-self: "Target selected."
```
