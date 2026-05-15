[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/RiptideSpell.java)

```yml
spell-class: ".targeted.RiptideSpell"
```

# Description:

Targeted spell. Causes the entity to play the Riptide animation for a specified duration of time.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `duration` | Duration specified in ticks before the Riptide animation ends. Set to 0 to define an infinite duration. | 40 (Integer) |

# Example:

```yaml
RiptideSpell:
    spell-class: ".targeted.RiptideSpell"
    duration: 40
```
