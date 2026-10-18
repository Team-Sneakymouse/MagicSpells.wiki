[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/PotionEffectSpell.java)

```yml
spell-class: ".targeted.PotionEffectSpell"
```

# Description
A targeted spell that applies a potion effect to a target or the caster.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `potion-effects` | List of potion effects to apply (see formats below). When set, used instead of the single-effect `type` path. | String List | `null` | no |
| `type` | Potion effect type when not using `potion-effects`. | Potion Effect Type | `speed` | yes |
| `duration` | How long, in ticks, to apply the potion effect for. | Integer | `0` | yes |
| `strength` | The level of potion to apply. This starts at 0, meaning `strength: 0` will give a level 1 potion effect. `strength: 1` will apply level 2, and so on. | Integer | `0` | yes |
| `icon` | Whether the potion effect shows an icon. | Boolean | `true` | yes |
| `hidden` | Makes the potion swirls invisible if turned on. | Boolean | `false` | yes |
| `ambient` | Makes the potion swirls more translucent if turned on. | Boolean | `false` | yes |
| `targeted` | By default this spell targets the caster. Set to true to make it target the targeted entity. | Boolean | `false` | no |
| `override` | Override existing effect type. | Boolean | `false` | no |
| `spell-power-affects-duration` | Whether spell power should affect the duration. | Boolean | `true` | no |
| `spell-power-affects-strength` | Whether spell power should affect the potion strength. | Boolean | `true` | no |

# Example:

```yaml
Potion:
    spell-class: ".targeted.PotionEffectSpell"
    type: speed
    duration: 80
    strength: 1
    can-target: caster
    ambient: false
    hidden: true
```

## Different formats for the potion effects.
```yaml
test:
  spell-class: ".targeted.PotionEffectSpell"
  potion-effects:
    # <effect> <duration> <strength> <ambient> <hidden> <icon>
    - speed 100 4 false false true
    # Flow style section
    - {type: speed, duration: 100, strength: 4, ambient: false, hidden: false, icon: true}
    # Block style section
    - type: speed
      duration: 100
      strength: 4
      ambient: false
      hidden: false
      icon: true
```

## Legacy effect names

Effect names accept modern registry keys (`slowness`, `instant_health`, …) and the older Bukkit names that differ from those keys: `slow`, `heal`, `harm`, `jump`, `confusion`, `fast_digging`, `slow_digging`, `increase_damage`, `damage_resistance`. Prefer modern keys in new configs.
