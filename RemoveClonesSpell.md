[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/RemoveClonesSpell.java)

```yml
spell-class: ".targeted.RemoveClonesSpell"
```

# Description
A targeted spell that removes marks near a targeted location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | Radius of the spell. | `10` | yes |
| `point-blank` | Should the spell search for marks at the caster's location? | `true` | no |
| `power-affects-radius` | Whether spell power multiplies `radius`. | `false` | yes |
| `clone-spells` | Internal name of the clone spells. If left blanc, it will affect all Clone Spells. | `null` | no |

# Example:

```yaml
dwarf-tools-gravedigger-removeclones:
    spell-class: ".targeted.RemoveClonesSpell"
    point-blank: false
    radius: 1.5
```
