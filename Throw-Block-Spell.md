[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ThrowBlockSpell.java)

```yml
spell-class: ".instant.ThrowBlockSpell"
```

# Description
Instant spell. Throws a block of the given type, which turns into a regular block when it lands. `block-type` may also be `primedtnt:<fuse>` for primed TNT (fuse may be an expression).

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `block-type` | The [type of block](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to throw, or `primedtnt:<fuse>`. | stone | no |
| `velocity` | The velocity of the thrown block. | 1 | yes |
| `y-offset` | The y-offset of the start location. | 0 | yes |
| `vertical-adjustment` | An adjustment to how high the block flies. | 0.5 | yes |
| `rotation-offset` | Which direction to throw the block, in degrees. A value of 0 is forward, 180 is backward, etc. | 0 | yes |
| `duration` | The duration in ticks after which the falling block (or the landed block) is removed. If this is greater than 0, the thrown block will also be removed on plugin reload. | 0 | yes |
| `apply-spell-power-to-velocity` | Whether to apply the Spell Power for this spell to the velocity. | false | no |
| `gravity` | Whether gravity should be applied to the thrown block. | true | no |
| `drop-item` | Whether to drop an item if the block is unable to land properly. | false | no |
| `prevent-blocks` | Completely prevents blocks from spawning. | false | no |
| `call-target-event` | Whether being hit by a falling block should count as being targeted by this spell. | true | no |
| `check-plugins` | Whether to attempt to alert other plugins that this damage is actually being caused by the casting player. | true | no |
| `ensure-spell-cast` | If this is true, the plugin will constantly monitor the thrown block to make sure the spell goes off. This may have a negative effect on performance, so if you don't need this feature you can turn it off. | true | no |
| `sticky-blocks` | If this is true, it will cause blocks to “stick” to walls, rather than hit them and fall down. | false | no |
| `power-affects-damage` | Whether spell power affects damage dealt by the thrown block. | true | yes |
| `remove-block-on-land-success` | Whether to remove the placed block after a successful land and `spell-on-land` cast. | false | no |
| `spell-on-land` | [Sub-spell](Spell-chaining#sub-spells) to cast when the block lands. | "" | no |

# Example:

```yml
anvil:
    spell-class: ".instant.ThrowBlockSpell"
    name: anvil
    cooldown: 10
    cast-item: blaze_rod
    description: Throws an anvil.
    block-type: anvil
    velocity: 1.0
    rotation-offset: 0
    vertical-adjustment: 0.5
    drop-item: false
    call-target-event: true
    cost:
        - mana 25
        - anvil 1
    str-cost: 25 mana and 1 anvil
```
