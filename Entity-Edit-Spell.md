[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/EntityEditSpell.java)

```yml
spell-class: ".targeted.EntityEditSpell"
```

# Description:

Targeted entity spell: You can edit the entity's attributes using this spell.

# Configuration:

| Option | Description | Default Value |
|--------|-------------|---------------|
| `attributes` | [Attribute list](Other-Data-Types#attributes) | |
| `toggle` | Toggles the applied modification. | `false` |

# Example:

```yml
speed:
    spell-class: ".targeted.EntityEditSpell"
    always-granted: true
    cast-item: stick
    toggle: false
    attributes:
      - generic_movement_speed 1 add_number
```
