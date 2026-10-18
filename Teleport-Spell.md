[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/TeleportSpell.java)

```yml
spell-class: ".targeted.TeleportSpell"
```

# Description
A targeted spell that teleports the caster to the location they're looking at.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `yaw` | The yaw to set the caster to when teleporting. Does nothing if set to `0`. | 0 | yes |
| `pitch` | The pitch to set the caster to when teleporting. Does nothing if set to `0`. | 0 | yes |
| `relative-offset` | Offset relative to the targeted location. By default moves the player up a tenth of a block to prevent falling through blocks. | 0,0.1,0 | no |
| `str-cant-teleport` | Message sent if the targeted block cannot be teleported to. | "" | no |

# Example:

```yaml
Teleport:
    spell-class: ".targeted.TeleportSpell"
    range: 30
    str-cant-teleport: "You can't teleport there!"
```
