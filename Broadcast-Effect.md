**Description:** Broadcasts a message

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/BroadcastEffect.java)

## Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `message` | Text to be sent. Supports color codes and these placeholders: `%a` - caster's name, `%t` - target's name, `%n` - entity's name. | "" | no |
| `range` | Range of the broadcast. (0 is global) | 0 | yes |
| `targeted` | Defines whether the message should be broadcast to the target instead. | false | no |

## Example:
```yaml
broadcast:
    spell-class: ".instant.DummySpell"
    effects:
        eff1:
            position: caster
            effect: broadcast
            message: "&bTest Broadcast!"
            range: 25
```