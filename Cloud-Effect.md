# Cloud Effect

[Source Code](https://github.com/Chronoken/EffectLib/blob/master/src/main/java/de/slikey/effectlib/effect/CloudEffect.java)

**Description:** This effect creates a puffy cloud.

## Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Type | Default | ConfigData |
|---|---|---|---|---|
| `cloudParticle` | The name of the particle that is displayed for the cloud. (uses different particle names compared to general magicspells). The list of these particles can be found [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/Particle.html). | String | `CLOUD` | no |
| `cloudColor` | The HEX color of the particle used for `cloudParticle`. `REDSTONE`, `SPELL_MOB` and `SPELL_MOB_AMBIENT` particles can be colored. | Hex/String | `null` | no |
| `cloudSpeed` | The speed of the cloud particles. | Float | `0` | no |
| `cloudParticles` | The number of particles that are displayed for the cloud. | Integer | `50` | no |
| `cloudSize` | The size of the cloud in blocks. | Float | `0.7` | no |
| `mainParticle` | The name of the particle that is displayed for the precipitation. (uses different particle names compared to general magicspells). The list of these particles can be found [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/Particle.html). | String | `WATER_DRIP` | no |
| `mainParticles` | The number of particles that are displayed for the precipitation. | Integer | `15` | no |
| `particleRadius` | The radius of the precipitation particles. Defaults to the `cloudSize` - 0.1. | Float | `0.6` | no |
| `yOffset` | Offset of the effect from the location on the y-axis. | Double | `0.8` | no |
| `increaseHeight` | Whether the effect increases its height every iteration. | Boolean | `true` | no |
| `type` | The type of effect used. The three types are `DELAYED`, `INSTANT`, and `REPEATING`. | String | `REPEATING` | no |
| `period` | How long to wait, in ticks, between each iteration. | Integer | `5` | no |
| `iterations` | Number of times to repeat the effect. | Integer | `50` | no |
| `radius` | Radius of the effect. | Integer | 3 | yes |

### Example:
```yaml
CloudExample:
    spell-class: ".instant.DummySpell"
    effects:
      Effect1:
        position: caster
        effect: effectlib 
        effectlib:
            class: CloudEffect
            cloudParticle: CLOUD
            cloudParticles: 50
            cloudSpeed: 0
            cloudSize: 0.7
            mainParticle: WATER_DRIP
            mainParticles: 15
            particleRadius: 0.6
            yOffset: 0.8
            increaseHeight: true
            type: REPEATING
            period: 5
            iterations: 50
```

