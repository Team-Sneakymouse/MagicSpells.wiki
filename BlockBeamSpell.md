[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/BlockBeamSpell.java)

```yml
spell-class: ".instant.BlockBeamSpell"
```

# Description
Instant spell: A ranged mechanic which shoots in a line that travels instantly to its end destination, using a block effect.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `block-type` | Type of the [block](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) used in the spell (also accepts [[Magic Items]] strings). | `stone` | no |
| `relative-offset` | Modifies the start location of the beam by the defined vector. | `0,0.5,0` | no |
| `target-relative-offset` | Modifies the entity target location of the beam by the defined vector. | `0,0.5,0` | no |
| `remove-delay` | Delay before removing the blocks. | `40` | yes |
| `health` | Health of each block. | `2000` | yes |
| `hit-radius` | Radius around the beam that will be collided with. | `2` | yes |
| `max-distance` | Max distance it will travel before removal. | `30` | yes |
| `vertical-hit-radius` | Radius of the vertical collision. | `2` | yes |
| `gravity` | How fast the beam falls, roughly in blocks per travelled distance. | `0` | yes |
| `y-offset` | Starting position of the beam according to caster's location. (Overrides relative-offset) | `0` | yes |
| `interval` | How often it will play the spell's listed effects in ticks. | `1` | yes |
| `rotation` | Rotation of the beam over time and distance to the degree given. | `0` | yes |
| `rotation-x` | Rotation of the beam around its x-axis. | `0` | yes |
| `rotation-y` | Rotation of the beam around its y-axis. | `0` | yes |
| `rotation-z` | Rotation of the beam around its z-axis. | `0` | yes |
| `beam-vert-offset` | Starting position vertically. | `0` | yes |
| `beam-horiz-offset` | Starting position horizontally. | `0` | yes |
| `beam-spread` | Effectively the opposite of accuracy. A higher number means less accurate. Used as the default for the vertical/horizontal spread options. | `0` | yes |
| `beam-vertical-spread` | Effectively the opposite of vertical accuracy. Defaults to `beam-spread`. | `beam-spread` (`0`) | yes |
| `beam-horizontal-spread` | Effectively the opposite of horizontal accuracy. Defaults to `beam-spread`. | `beam-spread` (`0`) | yes |
| `small` | Whether the blocks should be smaller. | `false` | no |
| `use-hp-fix` | Whether to use the hp fix. | `false` | no |
| `change-pitch` | Whether to change start location's pitch. | `true` | no |
| `stop-on-hit-entity` | Should the beam stop itself when it hits an entity? | `false` | no |
| `stop-on-hit-ground` | Should the beam stop itself when it hits the ground? | `false` | no |
| `spell` | [Sub-spell](Spell-chaining#sub-spells) cast on hit. | `""` | no |
| `spell-on-end` | [Sub-spell](Spell-chaining#sub-spells) cast on beam's end position. | `""` | no |
| `spell-on-hit-ground` | [Sub-spell](Spell-chaining#sub-spells) cast when the beam hits the ground. | `""` | no |

# Example:

```yml
Tree_Beam:
    spell-class: ".MultiSpell"
    name: "&2Tree &aBeam"
    spells:
        - Branch_Beam_1
        - Branch_Beam_2
        - Branch_Beam_3
        - Branch_Beam_4
        - Branch_Beam_5
    effects:
        1:
            position: caster
            effect: sound
            sound: block.grass.break
            volume: 5
            pitch: 0.5

Branch_Beam_1: &Branches
    spell-class: ".instant.BlockBeamSpell"
    helper-spell: true
    spell: Branch_Damage
    spell-on-hit-ground: Tree_Ground_Effect
    block-type: oak_wood
    change-pitch: false 
    stop-on-hit-ground: false 
    stop-on-hit-entity: false 
    health: 100
    use-hp-fix: false 
    target-relative-offset: 0,0,0
    beam-vert-offset: 0
    beam-horiz-offset: 0
    hit-radius: 1
    vertical-hit-radius: 2
    max-distance: 3
    remove-delay: 20
    rotation-x: 0
    rotation-y: 0
    rotation-z: 0
    interval: 0.5
    small: false
    rotation: 15
    gravity: -0.1
    relative-offset: 0,0.5,0
    
Branch_Beam_2:
    <<: *Branches
    spell-class: ".instant.BlockBeamSpell"
    rotation: -15
    gravity: -0.1
    beam-horiz-offset: 45
    relative-offset: 2.5,2,-0.5
    
Branch_Beam_3:
    <<: *Branches
    spell-class: ".instant.BlockBeamSpell"
    spell-on-end: Leaves_Beam_MULTI
    rotation: -15
    gravity: -0.1
    beam-horiz-offset: 45
    relative-offset: 4.5, 3.5, -2

Branch_Beam_4:
    <<: *Branches
    spell-class: ".instant.BlockBeamSpell"
    spell-on-end: Leaves_Beam_MULTI
    small: true
    rotation: -15
    gravity: -0.1
    beam-horiz-offset: 90
    relative-offset: 2, 3.5, -5
    
Branch_Beam_5:
    <<: *Branches
    spell-class: ".instant.BlockBeamSpell"
    spell-on-end: Leaves_Beam_MULTI
    small: true
    rotation: 15
    gravity: -0.1
    beam-horiz-offset: -90
    relative-offset: -2.5, 4.5, 7

Leaves_Beam_MULTI:
    spell-class: ".TargetedMultiSpell"
    helper-spell: true
    stop-on-fail: false
    require-entity-target: false
    spells:
        - Leaves_Beam_1
        - Leaves_Beam_2
        - Leaves_Beam_3
        - Leaves_Beam_4
        - Leaves_Beam_5
        - Leaves_Beam_6
        - Leaves_Beam_7

Leaves_Beam_1: &Leaves 
    spell-class: ".instant.BlockBeamSpell"
    helper-spell: true
    spell: Leaf_Damage
    block-type: oak_leaves
    change-pitch: false
    stop-on-hit-ground: false
    stop-on-hit-entity: false
    health: 100
    use-hp-fix: true 
    target-relative-offset: 0,0,0
    beam-vert-offset: 0
    hit-radius: 1
    vertical-hit-radius: 2
    gravity: 0
    beam-horiz-offset: -90
    interval: 0.5
    remove-delay: 20
    rotation-x: 0
    rotation-y: 0
    rotation-z: 0
    small: false
    max-distance: 6
    rotation: 30
    relative-offset: 0,0.5,0
    
Leaves_Beam_2:
    <<: *Leaves
    spell-class: ".instant.BlockBeamSpell"
    small: true
    rotation: 30
    max-distance: 6
    relative-offset: 0,1,0
    
Leaves_Beam_3:
    <<: *Leaves
    spell-class: ".instant.BlockBeamSpell"
    small: true
    rotation: 30
    max-distance: 6
    relative-offset: 0,0,0
 
Leaves_Beam_4:
    <<: *Leaves
    spell-class: ".instant.BlockBeamSpell"
    small: true
    rotation: 45
    max-distance: 4
    relative-offset: 0,1.4,0.3

Leaves_Beam_5:
    <<: *Leaves
    spell-class: ".instant.BlockBeamSpell"
    small: true
    rotation: 45
    max-distance: 4
    relative-offset: 0,-0.4,0.3

Leaves_Beam_6:
    <<: *Leaves
    spell-class: ".instant.BlockBeamSpell"
    small: true
    rotation: 90
    max-distance: 2
    relative-offset: 0,1.8,0.5

Leaves_Beam_7:
    <<: *Leaves
    spell-class: ".instant.BlockBeamSpell"
    small: true
    rotation: 90
    max-distance: 2
    relative-offset: 0,-0.8,0.5

Branch_Damage:
    spell-class: ".targeted.PainSpell"
    helper-spell: true
    damage: 4
    check-plugins: true
    ignore-armor: false
    can-target: players,nonplayers
    effects:
        1:
            position: target
            effect: particles
            particle-name: BLOCK_CRACK
            material: OAK_WOOD
            height-offset: 1
            horiz-spread: 1
            vert-spread: 1
            count: 10

Leaf_Damage:
    spell-class: ".targeted.PainSpell"
    helper-spell: true
    damage: 2
    check-plugins: true
    ignore-armor: false
    can-target: players,nonplayers
    effects:
        1:
            position: target
            effect: particles
            particle-name: BLOCK_CRACK
            material: OAK_LEAVES
            height-offset: 1
            horiz-spread: 1
            vert-spread: 1
            count: 20

Tree_Ground_Effect:
    spell-class: ".targeted.DummySpell"
    helper-spell: true
    effects:
        1:
            position: target
            effect: particles
            particle-name: EXPLOSION_NORMAL
            horiz-spread: 1
            vert-spread: 1
            count: 10
            speed: 0.25
```
