**Description:** Shows a message on your action bar.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/ActionBarTextEffect.java)

## Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `message` | Text to display. Supports color code and variable replacement. | null | no |
| `broadcast` | Defines if this message should be broadcast to all players. | false | no |

## Example:
```yaml
actionbar:
    spell-class: ".instant.DummySpell"
    effects:
        eff1:
            position: caster
            effect: actionbartext
            message: "&6&lThis is a test message!"
            broadcast: false
```