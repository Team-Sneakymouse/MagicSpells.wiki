[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ParticleCloudSpell.java)

```yml
spell-class: ".targeted.ParticleCloudSpell"
```

# Description
Targeted Spell that creates a particle cloud at the target location applying potion effects.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `relative-offset` | Relative offset from the target/caster. | Vector | `0,0.5,0` | no |
| `custom-name` | Name that displays above the cloud. | String | `null` | no |
| `particle-name` | Particle used to make the cloud. | String | `EXPLOSION_NORMAL` | no |
| `material` | [Material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) of the particle. | String | "" | no |
| `size` | Redstone size. | Float | `1` | no |
| `dust-color` | Redstone color. | String | `FF0000` | no |
| `color` | Potion color. | Integer | `0xFF0000` | yes |
| `wait-time-ticks` | Wait time ticks. | Integer | `10` | yes |
| `duration-ticks` | Duration ticks. | Integer | `60` | yes |
| `duration-ticks-on-use` | Duration ticks on use. | Integer | `0` | yes |
| `reapplication-delay-ticks` | Reapplication delay ticks. | Integer | `60` | yes |
| `radius` | Radius of the cloud. | Float | `5` | yes |
| `radius-on-use` | Radius on use. | Float | `0` | yes |
| `radius-per-tick` | Radius per tick. | Float | `0` | yes |
| `use-gravity` | Should the cloud use gravity? | Boolean | `false` | no |
| `can-target-entities` | Should the cloud target entities? | Boolean | `true` | no |
| `can-target-location` | Should the cloud target location? | Boolean | `true` | no |
| `potion-effects` | List of potion effects, check the format below | String List | `null` | no |

```yaml
particlecloud:
    spell-class: ".targeted.ParticleCloudSpell"
    particle-name: explosion_normal
    wait-time-ticks: 10
    duration-ticks: 100
    duration-ticks-on-use: 0
    reapplication-delay-ticks: 10
    radius: 3
    radius-on-use: 0
    radius-per-tick: 0.01
    potion-effects:
        - slowness 40 1 true true true
```
