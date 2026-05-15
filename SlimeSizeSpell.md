[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/SlimeSizeSpell.java)

```yml
spell-class: ".targeted.SlimeSizeSpell"
```

# Description:

Targeted Spell. Sets slime's size.

# Configuration Options:

| Option | Description | Default Value |
|---|---|---|
| `size` | Sets the slime's size through [variable modification](Variable-Modification#varmod). | `=5` |
| `min-size` | Minimum size. | `0` |
| `max-size` | Maximum size | `20` |

# Spell Example:

```yaml
slime: 
    spell-class: ".targeted.SlimeSizeSpell"
    cast-item: stick
    cooldown: 15
    size: =2
```
