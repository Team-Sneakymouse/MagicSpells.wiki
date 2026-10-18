[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ProjectileSpell.java)

```yml
spell-class: ".instant.ProjectileSpell"
```

# Description
Projectile Spell that shoots a normal entity projectile.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `projectile-type` | The [type of projectile](Other-Data-Types#projectile-types). | arrow | no |
| `relative-offset` | Relative offset applied at the start location. | 0,1.5,0 | no |
| `effect-offset` | Effect offset applied at the projectile location. | 0,0,0 | no |
| `tick-interval` | How often to play the particle effect and check hitboxes (in ticks). | 1 | yes |
| `spell-interval` | Casts the `spell-on-tick` each defined ticks. | 20 | yes |
| `special-effect-interval` | How often to play the particle effects (in ticks). | 0 | yes |
| `intermediate-effects` | How often to play particle effects between travelled locations. | 0 | yes |
| `intermediate-hitboxes` | How often to check hitboxes between travelled locations. | 0 | yes |
| `rotation` | Rotation of the start direction in angles. | 0 | yes |
| `velocity` | The velocity of the projectile. | 1 | yes |
| `hit-radius` | How far from the center of the projectile to look for entities to hit. | 2 | yes |
| `vertical-hit-radius` | How far vertically from the center of the projectile to look for entities to hit. | 2 | yes |
| `vertical-spread` | Effectively the opposite of vertical accuracy. A higher number means less accuracy. | 0 | yes |
| `horizontal-spread` | Effectively the opposite of horizontal accuracy. A higher number means less accuracy. | 0 | yes |
| `max-duration` | The maximum duration this projectile is allowed to exist (in seconds). | 10 | yes |
| `visible` | Whether the projectile entity is visible. | true | no |
| `gravity` | Should gravity be applied to the projectile? | true | no |
| `charged` | Should the wither skull be charged? | false | no |
| `incendiary` | Whether the projectile is incendiary. | false | no |
| `check-plugins` | Whether to check other plugins for targeting/damage. | true | no |
| `stop-on-modifier-fail` | Whether the projectile should disappear if `projectile-modifiers` fail. | true | no |
| `projectile-name` | Display name of the projectile entity (supports MiniMessage). | "" | no |
| `projectile-modifiers` | [[Modifiers]] for the projectile. If the modifier checks won't pass, the projectile will stop flying. | null | no |
| `spell` | The default [sub-spell](Spell-chaining#sub-spells) to cast on hit. Must be a targeted spell that can hit the ground or an entity, depending on how the options above are set up. | "" | no |
| `spell-on-tick` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile flies. Must be a targeted spell that can hit the ground, depending on how the options above are set up. | "" | no |
| `spell-on-hit-ground` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile hits ground. Must be a targeted spell that can hit the ground, depending on how the options above are set up. | "" | no |
| `spell-on-entity-location` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile hits an entity, firing at the location the projectile hits the entity. For example, if the projectile hits the head of a zombie, the spell provided will be cast at the zombie's head. Must be a targeted spell that can hit the ground. | "" | no |
| `spell-on-modifier-fail` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile's modifier list fails. Must be a targeted spell that can hit the ground, depending on how the options above are set up. (requires `projectile-modifiers`) | "" | no |
| `spell-after-duration` | [Sub-spell](Spell-chaining#sub-spells) to cast when the projectile reaches its max-duration. Must be a targeted spell that can hit the ground, depending on how the options above are set up. | "" | no |

# Example:

```yml
explosivearrow:
    spell-class: ".instant.ProjectileSpell"
    name: explosivearrow
    spell-icon: arrow
    description: Cause an explosion where an arrow lands
    cast-item: blaze_rod
    cooldown: 30
    projectile-type: arrow
    velocity: 1
    max-duration: 3
    spell: explode
    spell-on-hit-ground: explode
    cost:
        - mana 25
        - gunpowder 1
        - arrow 1
    str-cost: 25 mana, 1 gunpowder, and 1 arrow
    str-cast-self: You fire an explosive arrow.
```
