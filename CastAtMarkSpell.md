[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/CastAtMarkSpell.java)

```yml
spell-class: ".instant.CastAtMarkSpell"
```

# Description
Instant spell. Casts a spell at your mark.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `mark-spell` | The internal name of the mark spell. | `""` | no |
| `spell` | The internal name of the spell you want to cast at the mark. | `""` | no |
| `str-no-mark` | The message to send when the player doesn't have a mark set. | You do not have a mark specified | no |

# Example:

```yaml
castatmark:
  spell-class: ".instant.CastAtMarkSpell"
  mark-spell: mark
  spell: explode
  str-no-mark: "You do not have a mark specified"
```
