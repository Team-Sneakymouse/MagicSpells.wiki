[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/TelekinesisSpell.java)

```yml
spell-class: ".targeted.TelekinesisSpell"
```

# Description
A targeted spell that allows you to manipulate levers, pressure plates and buttons.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `check-plugins` | Check block-related plugins? | true | no |

# Example:

```yaml
telekinesis:
    spell-class: ".targeted.TelekinesisSpell"
    name: telekinesis
    spell-icon: lever
    cast-item: stick
    cooldown: 15
    range: 20
```
