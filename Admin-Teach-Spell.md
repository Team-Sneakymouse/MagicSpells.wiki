[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/AdminTeachSpell.java)

```yml
spell-class: ".command.AdminTeachSpell"
```

# Description
Console-oriented admin tool that grants spells to a player by permission-node names. Intended to be fast for admins; it does not perform many safety checks. Currently only casts from console.

Usage: `/cast <spell> <player> <node> [node...]` — asynchronously resolves spells matching the given permission nodes and adds them to the target's spellbook.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
This spell has no exclusive configuration options.

# Example:

```yml
adminteach:
    spell-class: ".command.AdminTeachSpell"
    always-granted: true
```
