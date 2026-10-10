[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/command/ResetSpell.java)

```yml
spell-class: ".command.ResetSpell"
```

# Description:

Placeholder command spell intended for resetting spellbooks, bindings, variables, marks, keybinds, and spellbook blocks. The cast implementation is currently a stub (no reset behavior yet). Planned argument format: `<player[,player...]>|all`.

# Configuration:

This spell has no exclusive configuration options. Shared options are documented on [[Spell Configuration]] and [[Spell Effects]].

# Example:

```yml
reset:
    spell-class: ".command.ResetSpell"
    always-granted: true
```
