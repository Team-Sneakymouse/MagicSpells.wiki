[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/NovaSpell.java)

```yml
spell-class: ".targeted.NovaSpell"
```

# Description
Creates an expanding block nova, which casts spells on its path.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `type` | [Block data](Other-Data-Types#block-data) | water | yes |
| `relative-offset` | Relative offset applied at the start location. | `0,0,0` | no |
| `spell-on-end` | Spell to cast when all block waves disappear. (requires remove-previous-blocks set to false) | "" | no |
| `spell` | [Sub-spell](Spell-chaining#sub-spells) to cast at each block, when a new wave forms. | "" | no |
| `spell-on-wave-remove` | [Sub-spell](Spell-chaining#sub-spells) to cast when the previous wave is removed. (requires `remove-previous-blocks` set to true) | "" | no |
| `radius` | Radius of the nova. | `3` | yes |
| `start-radius` | Start radius of the nova. | `0` | yes |
| `height-per-tick` | Height per new wave. | `0` | yes |
| `expand-interval` | Interval between forming a new wave. | `5` | yes |
| `expanding-radius-change` | Defines how big should each wave be, in blocks. | `1` | yes |
| `visible-range` | Visible range of the nova. | `20` | yes |
| `point-blank` | If set to `true`, the start location will be set to the caster's current location. | `true` | no |
| `circle-shape` | If set to `true`, nova will form a circle, if set to false, a square. | `false` | no |
| `remove-previous-blocks` | Whether it should remove the previous wave of blocks. | `true` | no |

# Example:

```yaml
Fire-Nova:
    spell-class: ".targeted.NovaSpell"
    name: "Fire Nova"
    cast-item: bone
    cooldown: 10
    cost:
        - mana 15
    str-cost: 15 mana
    str-cast-self: "You summon an expanding ring of fire."
    str-cast-others: "%a summons an expanding ring of fire."
    permission-name: fire_nova
    type: fire
    radius: 5
    expand-interval: 5
    visible-range: 50
    point-blank: true
    circle-shape: true
    spell: AOE_FIRE_NOVA
AOE_FIRE_NOVA:
    spell-class: ".targeted.AreaEffectSpell"
    helper-spell: true
    permission-name: fire_nova
    horizontal-radius: 1
    vertical-radius: 1
    can-target: players,nonplayers
    point-blank: false
    fail-if-no-targets: false
    spell-source-in-center: true
    spells:
        - COMBUST_FIRE_NOVA
COMBUST_FIRE_NOVA:
    spell-class: ".targeted.CombustSpell"
    helper-spell: true
    permission-name: fire_nova
    fire-ticks: 100
    fire-tick-damage: 1
    prevent-immunity: true
    check-plugins: true
    can-target: players,nonplayers
```
