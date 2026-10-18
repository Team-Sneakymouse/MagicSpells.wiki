[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/UpdateAllClonesSpell.java)

```yml
spell-class: ".targeted.UpdateAllClonesSpell"
```

# Description
Forces an update of all fake players (clones) tracked by the volatile/NMS handler — i.e. every CloneSpell-style false player, not only those near a location (contrast [[Update Clone Spell]]).

This class defines no exclusive YAML options.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
This spell has no exclusive configuration options.

# Example:

```yml
updateallclones:
    spell-class: ".targeted.UpdateAllClonesSpell"
    str-cast-self: "All clones updated."
```
