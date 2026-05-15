[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/TelekinesisSpell.java)

```yml
spell-class: ".targeted.TelekinesisSpell"
```

# Description:

A targeted spell that allows you to manipulate levers, pressure plates and buttons.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `check-plugins` | Check block related plugins? | true |

# Example:

```yaml
telekinesis:
    spell-class: ".targeted.TelekinesisSpell"
    name: telekinesis
    spell-icon: lever
    description: Manipulate switches and buttons remotely.
    cast-item: stick
    cooldown: 15
    range: 20
    cost:
        - mana 5
    str-cost: 5 mana
    str-no-target: You must target a switch or button.
```
