[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/AgeSpell.java)

```yml
spell-class: ".targeted.AgeSpell"
```

# Description
Targeted spell. A spell that sets the age of animals.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `age` | Age to apply. Negative values make a baby. | `0` | yes |
| `set-maturity` | If `false`, does not change the animal's age/maturity. | `true` | no |
| `apply-age-lock` | If `true`, locks the animal at the set age. | `false` | no |

# Example:

```yaml
age:
    spell-class: ".targeted.AgeSpell"
    age: 0
    set-maturity: true
    apply-age-lock: false
```
