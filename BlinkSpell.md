[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/BlinkSpell.java)

```yml
spell-class: ".targeted.BlinkSpell"
```

# Description:

Targeted spell. Warps to targeted block

# Configuration Options:

Range option controls how far the caster can blink.

| Option | Description | Default Value |
|---|---|---|
| `str-cant-blink` | If the blink fails it will send this message. | You can't blink there. |
| `pass-through-ceiling` | Whether to pass through ceilings or not. | false |

# Example:

```yaml
blink:
    spell-class: ".targeted.BlinkSpell"
    range: 20
```
