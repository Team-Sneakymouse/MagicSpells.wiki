[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/SwitchSpell.java)

```yml
spell-class: ".targeted.SwitchSpell"
```

# Description:

A targeted spell that switches you with your target.

# Configuration Options:

| Option | Description | Default Value |
|---|---|---|
| `switch-back` | Defines should caster swaps back with target after some time. Defines in ticks. | 0 |

# Example:

```yaml
switchspell:
    spell-class: ".targeted.SwitchSpell"
    switch-back: 0
```
