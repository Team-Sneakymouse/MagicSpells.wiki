[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/RotateSpell.java)

```yml
spell-class: ".targeted.RotateSpell"
```

# Description
Targeted Spell. Rotates the target's yaw or pitch by a specified amount.
Other options allow the caster to make the target face them and vice versa.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `rotation-yaw` | Amount of degrees the target's yaw rotates by. | 10 | yes |
| `rotation-pitch` | Amount of degrees the target's pitch rotates by. | 0 | yes |
| `random` | The target rotates by a random amount of degrees. | false | no |
| `affect-pitch` | Enables the use of `rotation-pitch`. | false | no |
| `mimic-direction` | Causes the caster/target to face in the same direction as the target/caster, depending on the `face` setting. | false | no |
| `face` | Controls the relation between the target and the caster - where they face. Valid values: `caster` (target faces caster), `target` (caster faces their target), `away-from-caster`, and `away-from-target`. | "" | no |

# Example:

```yaml
Rotate:
    spell-class: ".targeted.RotateSpell"
    name: Rotate
    cast-item: stick
    cooldown: 15
    random: true
```
