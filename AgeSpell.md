[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/AgeSpell.java)

```yml
spell-class: ".targeted.AgeSpell"
```

# Description:

Targeted spell. A spell that sets the age of animals.

# Configuration Options:

| Option | Description | Default Value |
|---|---|---|
| `age` | The age negative values will give you a baby. | 0 |
| `set-maturity` | If set to false won't change the state of the animal. | true |
| `apply-age-lock` | If set to true locks the animal at the set age. | false |

# Example:

```yaml
age:
    spell-class: ".targeted.AgeSpell"
    age: 0
    set-maturity: true
    apply-age-lock: false
```
