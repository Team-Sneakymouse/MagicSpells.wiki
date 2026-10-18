[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/BindSpell.java)

```yml
spell-class: ".command.BindSpell"
```

# Description
Binds a known spell to the item currently held in the caster's main hand (or to an empty fist if allowed). Usage: `/cast bind <spell name>`.

Players with the advanced bind permission can bind spells they do not personally know, subject to teach permissions and bindability rules.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `bindable-items` | Optional list of allowed cast items (Cast Item / magic item strings). If unset, any item may be used subject to the spell's own bind rules. | null | no |
| `allowed-spells` | Optional list of spell internal names that may be bound with this command. If unset, any bindable spell is allowed (subject to other checks). | null | no |
| `allow-bind-to-fist` | Whether binding is allowed when the hand is empty (air). | false | no |
| `str-usage` | Message when no spell name is provided or usage is invalid. | You must specify a spell name and hold an item in your hand. | no |
| `str-no-spell` | Message when the named spell is unknown or not known by the caster. | You do not know a spell by that name. | no |
| `str-cant-bind-item` | Message when the spell cannot be bound to the held item. | That spell cannot be bound to that item. | no |
| `str-cant-bind-spell` | Message when the spell cannot be bound to an item at all. | That spell cannot be bound to an item. | no |
| `str-spell-cant-bind` | Message when this bind command is not allowed for that spell (e.g. not in `allowed-spells`). | That spell cannot be bound like this. | no |

# Example:

```yml
bind:
    spell-class: ".command.BindSpell"
    allow-bind-to-fist: false
    str-usage: "Hold an item and /cast bind <spell>."
```
