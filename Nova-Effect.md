**Description:** Creates an expanding block nova

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/NovaEffect.java)

### Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Type | Default | ConfigData |
|---|---|---|---|---|
| `type` | Block type and its [block data](https://minecraft.fandom.com/wiki/Block_states). Format: `quartz_stairs[waterlogged=true]` | String | fire | yes |
| `types` | Block types that will be randomly appearing. | String List | null | no |
| `radius` | Radius of the nova. | Integer | `3` | yes |
| `range` | Display range of the nova. | Integer | `20` | yes |
| `circle-shape` | If set to true, nova will form a circle, if set to false, a square. | Boolean | `false` | no |
| `expanding-radius-change` | How big should each wave be, in blocks. | Integer | `1` | yes |
| `start-radius` | The starting radius of the nova. | Integer | `0` | yes |
| `height-per-tick` | Height per new wave. | Integer | `0` | yes |
| `expanding-radius-change` | How big should each wave be, in blocks. | Integer | `1` | yes |
| `expand-interval` | Interval between forming a new wave. | Integer | `5` | yes |
| `remove-previous-blocks` | Whether it should remove the previous wave of blocks. | Boolean | `true` | no |


### Example:
```yaml
nova:
    spell-class: ".instant.DummySpell"
    effects:
        eff1:
            position: caster
            effect: nova
            range: 1
            type: stone
            start-radius: 1
            expanding-radius-change: 1
            radius: 10
            circle-shape: true
            expand-interval: 4
```
