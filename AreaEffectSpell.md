[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/AreaEffectSpell.java)

```yml
spell-class: ".targeted.AreaEffectSpell"
```

# Description
The 'Area of Effect' spell is used for converting or applying, all spells listed in its string to an area, which is defined and limited by its configuration options.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `spells` | List of [sub-spells](Spell-chaining#sub-spells) to cast. | String List | `null` | no |
| `max-targets` | Max targets for the AOE. `0` means unlimited. | Integer | `0` | yes |
| `cone` | If `point-blank` is true, limits the AOE to a cone in front of the caster (degrees), like a sword sweep. `0` means full 360°. | Double | `0` | yes |
| `horizontal-cone` | If greater than `0`, excludes targets whose horizontal angle from the AOE facing exceeds this value (degrees). | Double | `0` | yes |
| `vertical-radius` | Vertical hit radius for the AOE. | Double | `5` | yes |
| `horizontal-radius` | Horizontal hit radius for the AOE. | Double | `10` | yes |
| `point-blank` | If `true`, AOE center is the caster's location. If `false`, center is the targeted block. | Boolean | `true` | yes |
| `circle-shape` | Whether the horizontal radius of the AOE should be circular. | Boolean | `false` | yes |
| `use-proximity` | Select targets by proximity. Only useful with `max-targets`. | Boolean | `false` | yes |
| `pass-targeting` | If `true`, the spell's can-target list is passed down to targeted entity spells in `spells` when casting. | Boolean | `true` | yes |
| `fail-if-no-targets` | If `false`, missing targets still counts as a successful cast for effects. | Boolean | `true` | yes |
| `reverse-proximity` | If `use-proximity` is enabled, prefer farther targets instead of nearer ones. | Boolean | `false` | yes |
| `spell-source-in-center` | If `point-blank` is `false` and this is `true`, sub-spells use the AOE center as their source. | Boolean | `false` | yes |

# Examples:
```yaml
sweep:
    spell-class: ".targeted.AreaEffectSpell"
    cast-item: watch
    horizontal-radius: 5
    vertical-radius: 3
    cone: 45
    spells: [pain]
    effects:
        Sound:
            position: caster
            sound: entity.player.attack.sweep
        Particles:
            position: special
            effect: particles
            forward-offset: 1
            height-offset: 1
            particle-name: SWEEP_ATTACK
            horiz-spread: 1
            vert-spread: 1
            count: 10
            speed: 0
pain:
    spell-class: ".targeted.PainSpell"
    damage: 2
```
```yaml
storm:
    spell-class: ".targeted.AreaEffectSpell"
    cast-item: paper
    horizontal-radius: 10
    vertical-radius: 10
    point-blank: false
    range: 200
    spells: [lightning]

lightning:
    spell-class: ".targeted.LightningSpell"
    no-damage: true
```
