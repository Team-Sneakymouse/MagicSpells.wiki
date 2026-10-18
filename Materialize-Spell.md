[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/MaterializeSpell.java)

```yml
spell-class: ".targeted.MaterializeSpell"
```

# Description
Materialize a block or pattern of blocks.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `block-type` | The [type of block](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to materialize. | `stone` | no |
| `reset-delay` | How long to wait before removing the materialized block. Set to 0 for permanent placement. | `0` | no |
| `falling` | Whether to make the materialized block fall (apply sand physics). | `false` | no |
| `apply-physics` | Whether to make the summoned block use normal physics. (Sand and gravel would fall, sugar cane would require sand/grass and water, etc.) | `true` | no |
| `check-plugins` | Whether the spell should check block-related plugins. | `true` | no |
| `play-break-effect` | Play the block break effect of the materialized block. | `true` | no |
| `str-failed` | Message sent to the caster when the spell fails. | "" | no |
| `use-pattern` | Enables the use of patterns. | `false` | no |
| `patterns` | Define a list of [blocks](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to be used per row. If there are more rows than pattern lists, it will repeat. It will go through until the pattern lists are all used up. | `null` | no |
| `restart-pattern-each-row` | Explanation listed below the config option boxes, as it's too long to fit in here. | `false` | no |
| `randomize-pattern` | Literally randomize a row's pattern. | `false` | no |
| `stretch-pattern` | Generates 1 floor, then stretches that result until the height is reached. | `false` | no |
| `area` | Define an area of blocks to materialize. | `1x1` | no |
| `height` | Define the area's height to materialize. | `1` | yes |
| `fall-height` | Change how high falling blocks fall from. | `0.5` | yes |
| `remove-blocks` | Whether the blocks should be removed. | `true` | no |

# Example:

```yml
water:
    spell-class: ".targeted.MaterializeSpell"
    name: water
    spell-icon: water_bucket
    description: Summons a water spring into existence.
    cast-item: stick
    cooldown: 120
    range: 8
    block-type: water
    reset-delay: 200
    apply-physics: true
    check-plugins: true
    cost:
        - mana 10
    str-cost: 10 mana
    str-no-target: No target found.
    str-failed: ""
```
