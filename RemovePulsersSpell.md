[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/RemovePulsersSpell.java)

```yml
spell-class: ".targeted.RemovePulsersSpell"
```

# Description
A targeted spell that removes pulsers near a targeted location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | Radius of the spell. | 10 | yes |
| `point-blank` | Should the spell search for Pulsers at the caster's location? | true | no |
| `power-affects-radius` | Should the radius be affected by the spell's power? | true | yes |
| `owned-pulsers-only` | Should the spell only affect the caster's own pulsers? | false | no |
| `pulser-spells` | Internal names of the pulser spells. If left blank, it will affect all PulserSpells. | null | no |

# Example:

```yaml
removePulsers:
    spell-class: ".targeted.RemovePulsersSpell"
    point-blank: true
    radius: 5
    owned-pulsers-only: true
    pulser-spells:
        - pulser1
```
