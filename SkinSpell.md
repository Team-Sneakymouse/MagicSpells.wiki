[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/SkinSpell.java)

```yml
spell-class: ".targeted.SkinSpell"
```

# Description
A targeted spell that sets the player's skin.

Use [this website](https://mineskin.org) to generate the skin data.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `texture` | The value of the texture. | null | no |
| `signature` | The signature of the texture. | null | no |

# Example:

```yaml
SkinReset:
    spell-class: ".targeted.SkinSpell"
    texture: ""
    signature: ""
    target-self: true
```
