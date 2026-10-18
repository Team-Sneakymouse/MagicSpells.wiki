[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/CrippleSpell.java)

```yml
spell-class: ".targeted.CrippleSpell"
```

# Description
A targeted spell that prevents the target from moving. It's a potion effect spell with fewer lines and specifically for slowness effect

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `effect-strength` | Slowness potion amplifier when `use-slowness-effect` is `true`. | `5` | yes |
| `effect-duration` | Slowness potion duration in ticks when `use-slowness-effect` is `true`. | `100` | yes |
| `portal-cooldown-ticks` | Portal cooldown to apply (ticks). Ignored if shorter than the target's existing portal cooldown. | `100` | yes |
| `use-slowness-effect` | Whether the target receives a slowness effect. | `true` | no |
| `apply-portal-cooldown` | Whether to set the target's portal cooldown when the new value is longer than the existing one. | `false` | no |
| `power-affects-duration` | Whether spell power multiplies `effect-duration`. | `true` | yes |
| `power-affects-portal-cooldown` | Whether spell power multiplies `portal-cooldown-ticks`. | `true` | yes |

## Example:
```yaml
cripple:
    spell-class: ".targeted.CrippleSpell"
    name: cripple
    description: Slow down a targeted enemy.
    cast-item: bone
    cooldown: 15
    range: 20
    effect-strength: 5
    effect-duration: 100
    can-target: players,nonplayers
    cost:
        - mana 10
    str-cost: 10 mana
```
