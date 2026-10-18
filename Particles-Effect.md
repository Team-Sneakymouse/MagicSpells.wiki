**Description:** Plays a particle effect.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/ParticlesEffect.java)

### Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Type | Default | ConfigData |
|---|---|---|---|---|
| `particle-name` | the name of the particle that is displayed. [List of particle names.](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/Particle.html) | String | "" | yes |
| `material` | [Material](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/Material.html) to use for the particle - if that particle supports material (block, falling dust, item). | String | "" | yes |
| `count` | The number of particles that are displayed in the effect. | Integer | 5 | yes |
| `speed` | The speed of the particle | Double | 0.2 | yes |
| `horiz-spread` | Defines how much the particle is spread horizontally. | Double | 0.2 | yes |
| `vert-spread` | Defines how much the particle is spread vertically. | Double | 0.2 | yes |
| `x-spread` | Defines x axis spread. | Double | 0.2 | yes |
| `y-spread` | Defines y axis spread. | Double | 0.2 | yes |
| `z-spread` | Defines z axis spread. | Double | 0.2 | yes |
| `size` | Defines particle size (currently only supported by the redstone / dust particle). | Double | 1 | yes |
| `color` | RGB particle color (`#rrggbb`). Used for `dust`, dust transitions, `flash`, `tinted_leaves`, and as the fallback for `argb-color` / `spell.color` / `trail.color`. | String | #ff0000 | yes |
| `argb-color` | ARGB particle color (`#aarrggbb`) for `entity_effect` (alpha = opacity). Falls back to `color` when unset. | String | (from `color`) | yes |
| `spell.color` | Color for `effect` / `instant_effect` particles (`Particle.Spell`). Falls back to `color`. | String | (from `color`) | yes |
| `spell.power` | Power for `effect` / `instant_effect` particles. | Float | 1 | yes |
| `trail.color` | Color for `trail` particles. Falls back to `color`. | String | (from `color`) | yes |
| `trail.duration` | Trail duration (ticks). Must be positive. | Integer | 20 | yes |
| `trail.origin` | Where the trail particle starts (`position`, `caster`, or `target`). | String | position | yes |
| `trail.target` | Where the trail aims (`position`, `caster`, or `target`). | String | position | yes |
| `trail.target-offset` | Absolute offset applied to the trail target (`x,y,z`). | String | 0,0,0 | yes |
| `trail.target-relative-offset` | Relative offset applied to the trail target (`x,y,z`). | String | 0,0,0 | yes |
| `force` | Whether to send the particle to players within an extended range and encourage their client to render it regardless of settings. | Boolean | False | no |
| `arrival-time` | Arrival time for vibration particles (ticks). | Integer | -1 | yes |
| `radius` | Receiver radius for location-based particle spawns. | Integer | 50 | yes |
| `sculk-charge-rotation` | Rotation for `sculk_charge` particles. | Float | 0 | yes |
| `shriek-delay` | Delay for `shriek` particles. | Integer | 0 | yes |
| `static-destination` | If true, vibration destination is computed once and kept static. | Boolean | false | no |
| `target` | Who receives the personal effect (`position`, `caster`, or `target`). | String | position | yes |
| `to-color` | End color for dust-transition particles. | String | #000000 | yes |
| `vibration-destination` | Where the vibration particle ends (`position`, `caster`, `target`, …). | String | position | yes |
| `vibration-offset` | Absolute offset for vibration destination (`x,y,z`). | String | 0,0,0 | no |
| `vibration-origin` | Where the vibration particle starts (`position`, `caster`, `target`, …). | String | position | yes |
| `vibration-relative-offset` | Relative offset for vibration destination (`x,y,z`). | String | 0,0,0 | no |

### Particle data types (Paper 26.2+)

| Particle | Required data | Config |
|---|---|---|
| `entity_effect` | `Color` (ARGB) | `argb-color` / `color` |
| `flash`, `tinted_leaves` | `Color` (RGB) | `color` |
| `effect`, `instant_effect` | `Particle.Spell` (color + power) | `spell.color`, `spell.power` |
| `trail` | `Particle.Trail` (target + color + duration) | `trail.*` |

If required particle data cannot be resolved (for example `trail.target: target` with no spell target), the effect is skipped instead of throwing and interrupting the cast.

All particle names can be found at https://hub.spigotmc.org/javadocs/spigot/org/bukkit/Particle.html.

### Example:
```yaml
lavabuff:
    spell-class: ".buff.DummySpell"
    duration: 10
    effect-interval: 5
    effects:
          lava:
               position: caster
               effect: particles
               particle-name: lava
               horiz-spread: 0.3
               vert-spread: 0.3
               speed: 0.2
               count: 8
```
