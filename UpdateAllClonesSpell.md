[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/UpdateAllClonesSpell.java)

```yml
spell-class: ".targeted.UpdateAllClonesSpell"
```

# Description:

Forces an update of all fake players (clones) tracked by the volatile/NMS handler — i.e. every CloneSpell-style false player, not only those near a location (contrast [[Update Clone Spell]]).

This class defines no exclusive YAML options.

# Configuration:

This spell has no exclusive configuration options. Shared options are documented on [[Spell Configuration]] and [[Spell Effects]].

# Example:

```yml
updateallclones:
    spell-class: ".targeted.UpdateAllClonesSpell"
    str-cast-self: "All clones updated."
```
