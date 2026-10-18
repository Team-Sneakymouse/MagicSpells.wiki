[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ProjectileModifySpell.java)

```yml
spell-class: ".targeted.ProjectileModifySpell"
```

# Description
`ProjectileModifySpell` modifies all nearby [[ParticleProjectiles\|Particle-Projectile-Spell]].

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `stop` | Whether matching projectiles should be stopped. | Boolean | `false` | yes |
| `circle-shape` | Whether the search area is circular. | Boolean | `false` | yes |
| `affect-owned-projectiles` | Whether to affect projectiles owned by the caster. | Boolean | `true` | yes |
| `affect-enemy-projectiles` | Whether to affect projectiles not owned by the caster. | Boolean | `true` | yes |
| `spell` | Sub-spell to cast. | String | "" | no |
| `cone` | If `point-blank` is set to true, which it is by default, this will make the AOE a cone instead of it being 360 degrees around the caster. Best way to explain it is that it works like the sweep attack on swords. Value is specified in degrees. | Integer | `0` | yes |
| `vertical-radius` | Vertical hit radius for the spell. | Integer | `5` | yes |
| `horizontal-radius` | Horizontal hit radius for the spell. | Integer | `10` | yes |
| `max-targets` | Max targets for the spell. | Integer | `0` | yes |
| `point-blank` | While set to true, when cast the start location of the spell will be the caster's location. When it's set to false, the spell center will be the block the caster was pointing at while casting the spell. | Boolean | `true` | no |
| `claim-projectiles` | Whether affected projectiles become owned by the caster. | Boolean | `false` | no |
| `projectile-velocity` | Modifies the velocity (its current velocity is multiplied by the set amount). | Float | `1` | yes |
| `projectile-acceleration` | Modifies `projectile-acceleration`. | Float | `0` | yes |
| `projectile-acceleration-delay` | Modifies `projectile-acceleration-delay`. | Integer | `0` | yes |
| `projectile-turn` | Modifies `projectile-turn`. | Float | `0` | yes |
| `projectile-vert-gravity` | Modifies `projectile-vert-gravity`. | Float | `0` | yes |
| `projectile-horiz-gravity` | Modifies `projectile-horiz-gravity`. | Float | `0` | yes |
| `tick-interval` | Modifies `tick-interval`. | Integer | `2` | yes |
| `spell-interval` | Modifies `spell-interval`. | Integer | `20` | yes |
| `intermediate-effects` | Modifies `intermediate-effects`. | Integer | `0` | yes |
| `special-effect-interval` | Modifies `special-effect-interval`. | Integer | `1` | yes |
| `max-duration` | Modifies `max-duration`. | Double | `0` | yes |
| `max-distance` | Modifies `max-distance`. | Double | `15` | yes |
| `intermediate-hitboxes` | Modifies `intermediate-hitboxes`. | Integer | `0` | yes |
| `tick-spell-limit` | Modifies `tick-spell-limit`. | Integer | `0` | yes |
| `max-entities-hit` | Modifies `max-entities-hit`. | Integer | `0` | yes |
| `hit-radius` | Modifies `hit-radius`. | Float | `1.5` | yes |
| `vertical-hit-radius` | Modifies `vertical-hit-radius`. | Float | `hit-radius` (1.5) | yes |
| `ground-hit-radius` | Modifies `ground-hit-radius`. | Integer | `1` | yes |
| `ground-vertical-hit-radius` | Modifies `ground-vertical-hit-radius`. | Integer | `ground-hit-radius` (1) | yes |
| `hug-surface` | Modifies `hug-surface`. | Boolean | `false` | no |
| `height-from-surface` | Modifies `height-from-surface`. | Float | `0.6` | yes |
| `controllable` | Modifies `controllable`. | Boolean | `false` | no |
| `hit-ground` | Modifies `hit-ground`. | Boolean | `true` | no |
| `hit-air-at-end` | Modifies `hit-air-at-end`. | Boolean | `false` | no |
| `hit-air-during` | Modifies `hit-air-during`. | Boolean | `false` | no |
| `hit-air-after-duration` | Modifies `hit-air-after-duration`. | Boolean | `false` | no |
| `stop-on-hit-ground` | Modifies `stop-on-hit-ground`. | Boolean | `true` | no |
| `stop-on-modifier-fail` | Modifies `stop-on-modifier-fail`. | Boolean | `true` | no |
| `spell-on-hit-air` | Modifies `spell-on-hit-air`. | String | "" | no |
| `spell-on-hit-self` | Modifies `spell-on-hit-self`. | String | "" | no |
| `spell-on-tick` | Modifies `spell-on-tick`. | String | "" | no |
| `spell-on-hit-ground` | Modifies `spell-on-hit-ground`. | String | "" | no |
| `spell-on-hit-entity` | Modifies `spell-on-hit-entity`. | String | "" | no |
| `spell-on-duration-end` | Modifies `spell-on-duration-end`. | String | "" | no |
| `spell-on-modifier-fail` | Modifies `spell-on-modifier-fail`. | String | "" | no |
| `spell-on-entity-location` | Modifies `spell-on-entity-location`. | String | "" | no |
| `projectile-modifiers` | Modifies `projectile-modifiers`. | String List | `null` | no |

This spell uses [[Spell Filter]] options (`spells`, `denied-spells`, `spell-tags`, `denied-spell-tags`).

# Examples:

```yaml
Slow-Motion:
    spell-class: ".targeted.ProjectileModifySpell"
    horizontal-radius: 20
    vertical-radius: 20
    point-blank: true
    projectile-velocity: 0.25
    spells:
        - PROJ_TEST1
```
