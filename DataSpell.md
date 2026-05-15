[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/DataSpell.java)

```yml
spell-class: ".targeted.DataSpell"
```

# Description:

Targeted spell. Fetches a specific data-element and places it in a variable

# Configuration Options:

| Option | Description | Default Value |
|---|---|---|
| `data-element` | Data elements can be found here [DataLivingEntity](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/util/data/DataLivingEntity.java) Or [DataEntity](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/util/data/DataEntity.java). | uuid |
| `variable-name` | Which variable to place the data-element in. |  |

# Example:

```yaml
variables:
  playeruuid:
    type: playerstring
    permanent: true
data:
  spell-class: ".targeted.DataSpell"
  target-self: true
  variable-name: playeruuid
  data-element: uuid
  str-cast-self: "Your UUID is %var:playeruuid%."
```
