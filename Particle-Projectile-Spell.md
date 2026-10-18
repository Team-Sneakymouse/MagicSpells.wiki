[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ParticleProjectileSpell.java)

```yml
spell-class: ".instant.ParticleProjectileSpell"
```

# Description
Fires a projectile that aims to hit a target with spells. You can configure it to have effects.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Variable Type | Default Value | ConfigData |
|---|---|---|---|---|
| `start-forward-offset` | Legacy alias used as the default for `start-x-offset` when that key is unset. | Float | 1 | yes |
| `start-x-offset` | Modifies the start x offset. Defaults to `start-forward-offset` when unset. | Float | 1 | yes |
| `start-y-offset` | Modifies the start y offset. | Float | 1 | yes |
| `start-z-offset` | Modifies the start z offset. | Float | 0 | yes |
| `target-y-offset` | Modifies the target's y offset. | Float | 0 | yes |
| `relative-offset` | Relative offset applied at the start location. (Overrides the start offset options above when used.) | String | 1,1,0 | no |
| `effect-offset` | Effect offset applied at the projectile location. | String | 0,0,0 | no |
| `projectile-acceleration` | Increases the projectile's speed over time. | Float | 0 | yes |
| `projectile-acceleration-delay` | How often should it increase the projectile's speed? (in ticks). | Integer | 0 | yes |
| `projectile-turn` | Rotates the projectile around this angle each tick it flies (forms a circle). | Float | 0 | yes |
| `projectile-velocity` | How fast the projectile moves, roughly in blocks per second. | Float | 10 | yes |
| `projectile-vert-offset` | An offset of the direction the projectile moves vertically in tangent values. | Float | 0 | yes |
| `projectile-horiz-offset` | An offset of the direction the projectile moves horizontally in degrees. | Float | 0 | yes |
| `vertical-rotation` | Vertical rotation applied to the projectile direction. | Double | 0 | yes |
| `horizontal-rotation` | Horizontal rotation applied to the projectile direction. | Double | 0 | yes |
| `x-rotation` | X-axis rotation applied to the projectile direction. | Double | 0 | yes |
| `projectile-gravity` | How fast the projectile falls, roughly in blocks per second. Used as the default for `projectile-vert-gravity`. | Float | 0 | yes |
| `projectile-vert-gravity` | How fast the projectile falls, roughly in blocks per second. (overrides `projectile-gravity`) | Float | same as `projectile-gravity` | yes |
| `projectile-horiz-gravity` | Applies gravity affecting its horizontal rotation (forms a spiral). | Float | 0 | yes |
| `projectile-spread` | Effectively the opposite of accuracy. A higher number means less accuracy. Used as the default for vertical/horizontal spread. | Float | 0 | yes |
| `projectile-vertical-spread` | Effectively the opposite of vertical accuracy. A higher number means less accuracy. (overrides `projectile-spread`) | Float | same as `projectile-spread` | yes |
| `projectile-horizontal-spread` | Effectively the opposite of horizontal accuracy. A higher number means less accuracy. (overrides `projectile-spread`) | Float | same as `projectile-spread` | yes |
| `tick-interval` | How often to play the particle effect and check hitboxes (in ticks). | Integer | 2 | yes |
| `spell-interval` | Used with the `hit-air-during` option, casts the `spell-on-tick` each defined ticks. | Integer | 20 | yes |
| `intermediate-effects` | How often to play the particle effects between travelled locations. | Integer | 0 | yes |
| `intermediate-hitboxes` | How often to check hitboxes between travelled locations. | Integer | 0 | yes |
| `special-effect-interval` | How often to play the particle effects (in ticks). | Integer | 1 | yes |
| `max-distance` | The maximum distance this particle is allowed to travel. | Double | 15 | yes |
| `max-duration` | The maximum duration this particle is allowed to exist. | Double | 0 | yes |
| `hit-radius` | How far from the center of the particle to look for entities to hit. | Float | 1.5 | yes |
| `vertical-hit-radius` | How far vertically from the center of the particle to look for entities to hit. Defaults to `hit-radius`. | Float | same as `hit-radius` | yes |
| `ground-hit-radius` | How far from the center of the particle to look for ground blocks. | Integer | 0 | yes |
| `ground-vertical-hit-radius` | How far vertically from the center of the particle to look for ground blocks. Defaults to `ground-hit-radius`. | Integer | same as `ground-hit-radius` | yes |
| `ground-materials` | A list of [block materials](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html), defined ground blocks for the projectile. | String List | null (non-pathable blocks by default) | no |
| `disallowed-ground-materials` | The ground [blocks](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) the projectile should ignore. You can use this to override some blocks in the default path-able list. | String List | null | no |
| `tick-spell-limit` | How many times can the `spell-on-tick` be casted? Works only if the value is more than 0. | Integer | 0 | yes |
| `max-entities-hit` | How many targets can it hit before it disappears. Forced to 1 when `stop-on-hit-entity` is true. | Integer | 0 | yes |
| `height-from-surface` | If `hug-surface` is true, this controls how high off the ground the projectile is. Only read when `hug-surface` is true. | Float | 0.6 | yes |
| `hug-surface` | Whether this projectile should hug the surface rather than follow an arc. If this is true, the `projectile-gravity` will be ignored. | Boolean | false | no |
| `controllable` | If set to true, the projectile will follow your cursor's direction. | Boolean | false | no |
| `sneak-inverts-direction` | If set to true and the projectile is controllable, the projectile will gravitate back to the caster while sneaking. | Boolean | false | yes |
| `check-plugins` | Whether to check other plugins for targeting. | Boolean | true | no |
| `change-pitch` | If set to false, the projectile's start location will set its pitch to 0. | Boolean | true | no |
| `hit-self` | Whether the projectile should hit the caster. | Boolean | false | no |
| `hit-ground` | Whether the projectile should trigger the spell upon running into the ground. | Boolean | true | no |
| `hit-players` | Whether the projectile should hit players. | Boolean | false | no |
| `hit-non-players` | Whether the projectile should hit non-players. | Boolean | true | no |
| `hit-air-at-end` | Whether the projectile should trigger the spell if it reaches max-distance without hitting anything. | Boolean | false | no |
| `hit-air-during` | Whether the projectile should trigger the spell all the way it travels. | Boolean | false | no |
| `hit-air-after-duration` | Whether the projectile should trigger the spell if it reaches `max-duration` without hitting anything. | Boolean | false | no |
| `stop-on-hit-entity` | Whether the projectile should stop upon hitting an entity. If this is false, it will continue through and could hit multiple targets. | Boolean | true | no |
| `stop-on-hit-ground` | Whether the projectile should stop upon hitting the ground. If this is false, it will pass through the ground and will not stop unless `max-distance` or `max-duration` is set. | Boolean | true | no |
| `stop-on-modifier-fail` | Whether the projectile should disappear if `projectile-modifiers` will fail. | Boolean | true | no |
| `allow-caster-interact` | Whether the caster can create interactions without other players. | Boolean | true | no |
| `power-affects-velocity` | Whether the spell power affects the velocity of the projectile. | Boolean | true | yes |
| `projectile-modifiers` | [[Modifiers]] for the projectile, if modifier check won't pass, the projectile will stop flying. | String List | null | no |
| `interactions` | Interaction list (`- projectileToCollideWith spellOnCollision`). | String List | null | no |
| `spell` | The default [sub-spell](Spell-chaining#sub-spells) to cast on hit. Must be a targeted spell that can hit the ground or an entity, depending on how the options above are set up. Also used as the default for the other `spell-on-*` options below (except `spell-on-entity-location`). | String | "" | no |
| `spell-on-hit-air` | [Sub-spell](Spell-chaining#sub-spells) to cast when it reaches max distance. Must be a targeted spell that can hit the ground or an entity, depending on how the options above are set up. (requires `hit-air-at-end`) | String | same as `spell` | no |
| `spell-on-hit-self` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile hits the caster. Must be a targeted spell that can hit the ground or an entity, depending on how the options above are set up. (requires `hit-self`) | String | same as `spell` | no |
| `spell-on-tick` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile flies. Must be a targeted spell that can hit the ground, depending on how the options above are set up. (requires `hit-air-during` and `spell-interval`) | String | same as `spell` | no |
| `spell-on-hit-ground` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile hits the ground. Must be a targeted spell that can hit the ground, depending on how the options above are set up. (requires `hit-ground`) | String | same as `spell` | no |
| `spell-on-hit-entity` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile hits a target. Must be a targeted spell that can hit the ground or an entity, depending on how the options above are set up. (requires `hit-players` or `hit-non-players`) | String | same as `spell` | no |
| `spell-on-duration-end` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile reaches its `max-duration`. Must be a targeted spell that can hit the ground, depending on how the options above are set up. (requires `hit-air-after-duration`) | String | same as `spell` | no |
| `spell-on-modifier-fail` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile's modifier list fails. Must be a targeted spell that can hit the ground, depending on how the options above are set up. (requires `projectile-modifiers`) | String | same as `spell` | no |
| `spell-on-entity-location` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile hits a target. Must be a targeted spell that can hit the ground. | String | "" | no |

# Example:

```yml
proj_test:
    spell-class: ".instant.ParticleProjectileSpell"
    change-pitch: true
    controllable: false
    projectile-velocity: 10
    tick-interval: 1
    max-distance: 40
    special-effect-interval: 1
    stop-on-hit-entity: false
    stop-on-hit-ground: true
    relative-offset: 0,1,0
    effects:
        eff1:
            position: special
            effect: particles
            particle-name: REDSTONE
            color: FFFF00
            horiz-spread: 0.1
            vert-spread: 0.1
            size: 1
            count: 25
```
