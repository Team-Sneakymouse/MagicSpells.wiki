[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/ResetSpell.java)

```yml
spell-class: ".command.ResetSpell"
```

# Description
Placeholder command spell intended for resetting spellbooks, bindings, variables, marks, keybinds, and spellbook blocks. The cast implementation is currently a stub (no reset behavior yet). Planned argument format: `<player[,player...]>|all`.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
This spell has no exclusive configuration options.

# Example:

```yml
reset:
    spell-class: ".command.ResetSpell"
    always-granted: true
```
