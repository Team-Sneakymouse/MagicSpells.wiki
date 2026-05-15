**Description:** Creates a 'cloud' of particles.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spelleffects/ParticleCloudEffect.java)

### Configuration:
| Option | Description | Default Value |
|---|---|---|
| `duration` | How long should the cloud last (in ticks) | 60 |
| `radius-per-tick` | How much bigger should the radius get every tick? | 0 |
| `particle` | The particle name to use for the cloud. [List of particle names.](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/Particle.html) | EXPLOSION_NORMAL |
| `radius` | The initial radius for the cloud | 5 |
| `y-offset` | the starting y offset of the effect | 0 |

### Example:
```yaml
cloud:
    spell-class: .instant.DummySpell
    effects:
        '1':
            position: caster
            effect: particlecloud
            duration: 200
            radius-per-tick: 0.1
            y-offset: 8
```