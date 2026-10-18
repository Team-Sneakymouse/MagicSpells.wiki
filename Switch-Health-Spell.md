[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/SwitchHealthSpell.java)

```yml
spell-class: ".targeted.SwitchHealthSpell"
```

# Description
A targeted spell that allows you to switch health with an enemy.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `require-lesser-health-percent` | Whether to require that the caster have a lower health percentage than the target. | false | no |
| `require-greater-health-percent` | Whether to require that the caster have a higher health percentage than the target. | false | no |

# Example:

```yaml
switchhealth:
    spell-class: ".targeted.SwitchHealthSpell"
    range: 10
    can-target: players,nonplayers
```
