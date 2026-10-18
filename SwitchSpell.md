[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/SwitchSpell.java)

```yml
spell-class: ".targeted.SwitchSpell"
```

# Description
A targeted spell that switches you with your target.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `switch-back` | If greater than `0`, switches the caster and target back after this many ticks. | 0 | yes |

# Example:

```yaml
switchspell:
    spell-class: ".targeted.SwitchSpell"
    switch-back: 0
```
