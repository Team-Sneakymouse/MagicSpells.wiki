[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/HomingMissileSpell.java)

```yml
spell-class: ".targeted.HomingMissileSpell"
```

# Description
A targeted spell that shoots a homing missile made of particles.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `homing-modifiers` | [[Modifiers]] for the missile, if the modifier checks won't pass, the missile will stop flying. | `null` | no |
| `effect-offset` | Offset applied to effect locations. | `0,0,0` | no |
| `relative-offset` | Relative offset applied at the start location. | `0,0.6,0` | no |
| `target-relative-offset` | Relative offset applied at the target location. | `0,0.6,0` | no |
| `hit-ground` | Whether the missile should trigger the spell upon running into the ground. | `false` | no |
| `hit-air-during` | Whether the missile should trigger the spell all the way it travels. | `false` | no |
| `stop-on-hit-target` | Whether the missile stops when it hits its target. | `true` | no |
| `stop-on-hit-ground` | Whether the missile should stop upon hitting the ground. If this is false, it will pass through the ground and will not stop unless `max-duration` is set. | `false` | no |
| `stop-on-modifier-fail` | Whether the missile should disappear if `homing-modifiers` will fail | `true` | no |
| `hit-air-after-duration` | Whether the missile should trigger the spell if it reaches `max-duration` without hitting anything. | `false` | no |
| `hug-surface` | Whether this projectile should hug the surface rather than follow an arc. If this is true, the `projectile-gravity` will be ignored. | `false` | no |
| `height-from-surface` | If `hug-surface` is true, this controls how high off the ground the projectile is. | `0.6` | yes |
| `spell` | The default [sub-spell](Spell-chaining#sub-spells) to cast on hit. Must be a targeted spell that can hit the ground or an entity, depending on how the options above are set up. | "" | no |
| `spell-on-hit-air` | [Sub-spell](Spell-chaining#sub-spells) to cast during the missile flight duration. Must be a targeted spell that can hit the ground or an entity, depending on how the options above are set up. (requires `hit-air-during` and `spell-interval`) | "" | no |
| `spell-on-hit-ground` | [Sub-spell](Spell-chaining#sub-spells) to cast when the missile hits ground. Must be a targeted spell that can hit the ground, depending on how the options above are set up. (requires `hit-ground`) | "" | no |
| `spell-on-modifier-fail` | [Sub-spell](Spell-chaining#sub-spells) to cast when the missile's modifier list fails. Must be a targeted spell that can hit the ground, depending on how the options above are set up. (requires `homing-modifiers`) | "" | no |
| `spell-after-duration` | [Sub-spell](Spell-chaining#sub-spells) to cast when the missile reaches its `max-duration`. Must be a targeted spell that can hit the ground, depending on how the options above are set up. (requires `hit-air-after-duration`) | "" | no |
| `spell-on-entity-location` | [Sub-spell](Spell-chaining#sub-spells) to cast when the missile hits a target. Must be a targeted spell that can hit the ground. | "" | no |
| `max-duration` | The maximum duration this missile is allowed to exist. (in seconds) | `20` | yes |
| `y-offset` | Modifies the start y offset. (overrides `relative-offset`) | `0.6` | yes |
| `hit-radius` | How far from the center of the missile to look for entities to hit. | `1.5` | yes |
| `vertical-hit-radius` | How far vertically from the center of the missile to look for entities to hit. | `hit-radius` (1.5) | yes |
| `projectile-inertia` | Missile's inertia. | `1.5` | yes |
| `projectile-velocity` | How fast the missile moves, roughly in blocks per second. | `5` | yes |
| `tick-interval` | How often to play the particle effect and check hitboxes (in ticks) | `2` | yes |
| `spell-interval` | Used with the `hit-air-during` option, casts the `spell-on-hit-air` each defined ticks | `20` | yes |
| `special-effect-interval` | How often to play the particle effects (in ticks) | `2` | yes |
| `intermediate-special-effect-locations` | How often to play the particle effects between travelled locations (in ticks) | `0` | yes |

# Example:

```yaml
Homing-Missile:
    spell-class: ".targeted.HomingMissileSpell"
    name: "Homing Missile"
    range: 100
    cast-item: bone
    permission-name: homing_missile
    projectile-velocity: 15
    projectile-inertia: 1.5
    max-duration: 5
    tick-interval: 1
    special-effect-interval: 1
    relative-offset: 1,1,0
    target-relative-offset: 0,1,0
    can-target: players,nonplayers
    spell: DMG_HOMING_MISSILE
    effects:
        eff1:
            position: special
            effect: effectlib
            effectlib:
                class: SphereEffect
                particle: REDSTONE
                color: FF00FF
                radius: 0.35
                particles: 20
                iterations: 1
                period: 1
                visibleRange: 100
DMG_HOMING_MISSILE:
    spell-class: ".targeted.PainSpell"
    helper-spell: true
    permission-name: homing_missile
    damage: 4
    ignore-armor: true
    check-plugins: true
    can-target: players,nonplayers
```
