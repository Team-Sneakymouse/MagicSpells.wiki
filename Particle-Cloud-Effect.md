**Description:** Creates a 'cloud' of particles.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/ParticleCloudEffect.java)

### Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `duration` | How long should the cloud last (in ticks) | 60 | yes |
| `radius-per-tick` | How much bigger should the radius get every tick? | 0 | yes |
| `particle` | The particle name to use for the cloud. [List of particle names.](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/Particle.html) | EXPLOSION_NORMAL | no |
| `radius` | The initial radius for the cloud | 5 | yes |
| `y-offset` | the starting y offset of the effect | 0 | yes |
| `color` | Cloud / particle color (RGB int or hex, depending on effect). | 0xFF0000 | yes |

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