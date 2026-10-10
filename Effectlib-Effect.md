**Description:** Allows you to use effectlib effects in your spells (Effectlib is an external plugin that allows you to create things like particle spheres easily)

**Plugin Source:** https://github.com/Chronoken/EffectLib

### Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

* This configuration should be under the `effectlib` configuration section. `effectlib` should be on the same level as `position` and the rest of spell effect options.
* `subeffect` TODO

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `class` | Defines the effectlib class. A list of these classes can be found [[here\|List-of-Effectlib-Classes]]. | | no |
| `type` | The three types of effects are `delayed`, `instant`, and `repeating`. `delayed` effects are delayed once based on the interval of time specified in the `delay` option. `instant` effects are played once instantly. `repeating` effects are played instantly several times based on the interval of time specified in the `period` option and the number of times specified in the `iterations` option. | `Varies` | yes |
| `particle` | The name of the particle that is displayed. Use Spigot particle names which can be found [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/Particle.html). | `spell_mob` | yes |
| `color` | The HEX color of the particle. `REDSTONE`, `SPELL_MOB` and `SPELL_MOB_AMBIENT` particles can be colored. | `000000` | yes |
| `colors` | String list of hex colors separated by `,`. A random one is chosen. |  | yes |
| `toColor` | The HEX color for a redstone particle to transition to. | `000000` | yes |
| `toColors` | String list of hex colors separated by `,`. A random one is selected. |  | yes |
| `shriekDelay` | Integer - Used only by the shriek particle in 1.19 and up. |  | yes |
| `sculkChargeRotation` | Float - Used only by the `sculk_charge` particle in 1.19 and up. |  | yes |
| `arrivalTime` | Integer - Used only by the vibration particle in 1.17 and up. |  | yes |
| `speed` | The speed of the particle. | `0` | yes |
| `particleData` | This is a still-working precursor for `speed`. | `0` | yes |
| `delay` | A delay before the effect is played (in ticks). | `0` | yes |
| `period` | How many ticks in between each iteration. | `1` | yes |
| `iterations` | How many times the effect is played. | `0` | yes |
| `duration` | Defined with milliseconds. If set, this will adjust iterations to match the defined delay such that the effect lasts a specific duration. |  | yes |
| `probability` | Probability that this effect will play on each iteration. This is a float number from 0-1. | `1` | yes |
| `visibleRange` | Display particles to players within this radius. | `32` | yes |
| `autoOrient` | If `true`, and a "target" Location or Entity is set, the two Locations will orient to face one another. | `false` | yes |
| `offset` | The x,y,z offset relative to the caster, will not follow where you look. | `0,0,0` | yes |
| `relativeOffset` | The `x,y,z` offset relative to the caster, will follow where you look. | `0,0,0` | yes |
| `targetOffset` | Will offset the target location. | `0,0,0` | yes |
| `yaw`, `yawOffset` | Used to modify the direction of the origin location. | `0` | yes |
| `pitch`, `pitchOffset` | Used to modify the direction of the origin location. | `0` | yes |
| `updateLocations` | If `true`, and a "target" Location or Entity is set, the two Locations will orient to face one another. | `true` | yes |
| `updateDirections` | If set to `false`, Entity-bound directions will not update during the Effect. | `true` | yes |
| `material` | Defines the block type to be used in `BLOCK_CRACK`, `BLOCK_DUST` and `FALLING_DUST`. | `""` | yes |
| `materialData` | The data value of the material being used. | `0` | yes |
| `blockData` | A string with [block states](https://minecraft.fandom.com/wiki/Block_states) inside square brackets. |  | yes |
| `blockDuration` | Fake block duration. |  | yes |
| `particleCount` | Amount of particles played in one iteration. | `1` | yes |
| `particleOffsetX` | This can be used to apply x offset to spawned particles. | `0` | yes |
| `particleOffsetY` | This can be used to apply y offset to spawned particles. | `0` | yes |
| `particleOffsetZ` | This can be used to apply z offset to spawned particles. | `0` | yes |
| `particleSize` | Used to scale up or down the size of redstone particles. | `1` | yes |
| `asynchronous` | Generally this shouldn't be changed, unless you want to make an async effect synchronous. `TurnEffect` & `JumpEffect` do not support this. | `true` | yes |
| `disappearWithOriginEntity` | Should this effect stop playing if the origin entity becomes invalid? | `false` | yes |
| `disappearWithTargetEntity` | Should this effect stop playing if the target entity becomes invalid? | `false` | yes |
| `effectlib` | Configuration section for EffectLib options (same level as `position`). | null | no |

A list of classes and their specific options can be found here:
* On [[our wiki\|List-of-Effectlib-Classes]]
* On the [EffectLib's official wiki](http://reference.elmakers.com/#effectlib)

### Example:
```yaml
sphere:
    spell-class: ".instant.DummySpell"
    effects:
      Effect1:
        position: caster
        effect: effectlib 
        effectlib:
            class: SphereEffect
            particle: REDSTONE
            color: 2AB4DD
            radius: 1
            particles: 10
            period: 1
            iterations: 1
            relativeOffset: 0,1,0
            delay: 0
      Effect2:
        position: caster
        effect: effectlib 
        effectlib:
            class: SphereEffect
            particle: REDSTONE
            color: 2AB4DD
            radius: 1
            particles: 10
            period: 1
            iterations: 1
            relativeOffset: 0,2,0
            delay: 0
```
