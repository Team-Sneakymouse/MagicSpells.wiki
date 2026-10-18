[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/HomingProjectileSpell.java)

```yml
spell-class: ".targeted.HomingProjectileSpell"
```

# Description
A targeted spell that shoots a homing missile made of a projectile.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `projectile-type` | The [type of projectile](Other-Data-Types#projectile-types). | `arrow` | no |
| `relative-offset` | Relative offset applied at the start location. | `0.5,0.5,0` | no |
| `target-relative-offset` | Relative offset applied at the target location. | `0,0.5,0` | no |
| `tick-interval` | How often to play the particle effect and check hitboxes (in ticks) | `1` | yes |
| `spell-interval` | Used with the `hit-air-during` option, casts the `spell-on-hit-air` each defined ticks | `20` | yes |
| `special-effect-interval` | How often to play the particle effects (in ticks) | `0` | yes |
| `intermediate-special-effect-locations` | How often to play the particle effects between travelled locations (in ticks) | `0` | yes |
| `velocity` | The velocity of the missile. | `1` | yes |
| `hit-radius` | How far from the center of the missile to look for entities to hit. | `2` | yes |
| `vertical-hit-radius` | How far vertically from the center of the missile to look for entities to hit. | `2` | yes |
| `stop-on-modifier-fail` | Whether the missile should disappear if `homing-modifiers` will fail | `true` | no |
| `power-affects-velocity` | Whether spell power multiplies velocity. | `true` | yes |
| `max-duration` | The maximum duration this missile is allowed to exist. (in seconds) | `10` | yes |
| `spell` | The default [sub-spell](Spell-chaining#sub-spells) to cast on hit. Must be a targeted spell that can hit the ground or an entity, depending on how the options above are set up. | "" | no |
| `spell-on-hit-air` | [Sub-spell](Spell-chaining#sub-spells) to cast when it reaches max distance. Must be a targeted spell that can hit the ground or an entity, depending on how the options above are set up. (requires `spell-interval`) | "" | no |
| `projectile-name` | Name of the projectile | "" | no |
| `spell-on-hit-ground` | [Sub-spell](Spell-chaining#sub-spells) to cast when the missile hits ground. Must be a targeted spell that can hit the ground, depending on how the options above are set up. | "" | no |
| `spell-on-modifier-fail` | [Sub-spell](Spell-chaining#sub-spells) to cast when the missile's modifier list fails. Must be a targeted spell that can hit the ground, depending on how the options above are set up. (requires `homing-modifiers`) | "" | no |
| `spell-after-duration` | [Sub-spell](Spell-chaining#sub-spells) to cast when the missile reaches its max-duration. Must be a targeted spell that can hit the ground, depending on how the options above are set up. | "" | no |
| `homing-modifiers` | [[Modifiers]] for the missile, if the modifier check won't pass, the missile will stop flying. | `null` | no |

# Example:

```yml
Homing-Projectile:
    spell-class: ".targeted.HomingProjectileSpell"
    name: "Homing Projectile"
    range: 100
    cooldown: 10
    cast-item: bone
    permission-name: homing_missile
    projectile-type: enderpearl
    projectile-name: "&e&lEnderPearl"
    velocity: 0.75
    max-duration: 10
    hit-radius: 2
    vertical-hit-radius: 2
    tick-interval: 1
    special-effect-interval: 1
    relative-offset: 1,1,0
    target-relative-offset: 0,1,0
    can-target: players,nonplayers
    spell: DMG_HOMING_PROJECTILE
    effects:
        eff1:
            position: target
            effect: particles
            height-offset: 1
            particle-name: explosion_large
            horiz-spread: 0.25
            vert-spread: 0.25
            speed: 0
            count: 5
        eff2:
            position: special
            effect: particles
            particle-name: redstone
            color: 000000
            horiz-spread: 0.1
            vert-spread: 0.1
            count: 10
DMG_HOMING_PROJECTILE:
    spell-class: ".targeted.PainSpell"
    helper-spell: true
    permission-name: homing_missile
    damage: 4
    ignore-armor: true
    check-plugins: true
    can-target: players,nonplayers
```
