[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/UndoPasteSpell.java)

```yml
spell-class: ".instant.UndoPasteSpell"
```

# Description
Instant spell. Forces a premature expiration of the listed PasteSpell, restoring every temporary block from that paste (or the caster's pastes only). Unlike [[UndoSpell]], which undoes Altered Block Manager changes in a location radius, this spell targets an entire paste cast by paste name / player.

Temporary PasteSpell changes are registered with the Altered Block Manager, so individual paste blocks can also be undone by UndoSpell if they fall within its radius.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `ignore-other-players` | Whether it should only revert paste spells that were cast by the caster. | false | no |
| `paste-name` | The name of the PasteSpell that this spell can revert. | "" | no |

# Example:

```yaml
admin-devilsTail-destroyBuild:
    spell-class: ".instant.UndoPasteSpell"
    paste-name: admin-devilsTail-pasteDvil
    ignore-other-players: true
```
