[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/DataSpell.java)

```yml
spell-class: ".targeted.DataSpell"
```

# Description
Targeted spell. Fetches a specific data-element and places it in a variable

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `variable-name` | Variable to store the data element in. | `""` | no |
| `data-element` | Data key. See [DataLivingEntity](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/util/data/DataLivingEntity.java) or [DataEntity](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/util/data/DataEntity.java). | `uuid` | no |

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
