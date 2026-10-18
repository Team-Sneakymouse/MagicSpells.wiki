[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/UnbindSpell.java)

```yml
spell-class: ".command.UnbindSpell"
```

# Description
Removes a spell binding from the held item. Usage: `/cast unbind <spell>`, or `/cast unbind *` to clear all bindings on the held item.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `allowed-spells` | Optional list of spell internal names that may be unbound with this command. If unset, any bound spell may be unbound (subject to other checks). | null | no |
| `str-usage` | Message when no spell name is provided. | You must specify a spell name. | no |
| `str-no-spell` | Message when the spell is unknown/not known. | You do not know a spell by that name. | no |
| `str-not-bound` | Message when that spell is not bound to the held item. | That spell is not bound to that item. | no |
| `str-unbind-all` | Message when all bindings on the item are cleared. | All spells from your item were cleared. | no |
| `str-cant-unbind` | Message when unbinding this spell is not allowed. | You cannot unbind this spell | no |
| `str-cant-bind-spell` | Message when the spell cannot be bound/unbound as an item spell. | That spell cannot be bound to an item. | no |

# Example:

```yml
unbind:
    spell-class: ".command.UnbindSpell"
    str-usage: "Hold the item and /cast unbind <spell>."
```
