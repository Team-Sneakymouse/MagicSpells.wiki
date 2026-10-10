# Example:

```yml
job-lumber-woodPickupBuff:
    spell-class: ".buff.DummySpell"
    duration: 180
    toggle: false
    effects: 
      1:
        position: buff
        effect: particles
        particle-name: falling_dripstone_water
        height-offset: 1.6
        horiz-spread: .3
        effect-interval: 20 
      2:
        position: buff
        effect: particles
        particle-name: rain
        horiz-spread: .2
        vert-spread: 0
        height-offset: .5
        speed: .4
        effect-interval: 40
        count: 10
```


# Configuration:

| Option | Description | Variable Type | Default | ConfigData |
|--------|-------------|---------------|---------|------------|
| `targeted` | Defines if this spell should become a targeted spell (it will accept [[Targeted Spell]] Configuration options). For versions below **MS 4.0** this option will not be able to target entities other than players. | Boolean | false | no |
| `toggle` | Defines whether the spell can be deactivated while it's still active. It will only apply cooldown when its duration fades. | Boolean | true | no |
| `duration` | Buff spell duration specified in seconds before the buff expires. Set to 0 to define an infinite duration. | Float | 0 | no |
| `power-affects-duration` | Defines whether Spell Power can affect the duration of the spell. | Boolean | true | yes |
| `cancel-on-give-damage` | Defines whether the buff spell will cancel if the caster deals damage to another entity. | Boolean | false | no |
| `cancel-on-take-damage` | Defines whether the buff spell will cancel if the caster receives damage. | Boolean | false | no |
| `cancel-on-death` | Defines whether the buff spell will cancel if the caster dies. | Boolean | false | no |
| `cancel-on-teleport` | Defines whether the buff spell will cancel if the server emits a teleport event for the caster. | Boolean | false | no |
| `cancel-on-change-world` | Defines whether the buff spell will cancel if the caster switches worlds. | Boolean | false | no |
| `cancel-on-spell-cast` | Defines whether the buff spell will cancel if the caster casts a spell. | Boolean | false | no |
| `cancel-on-logout` | Defines whether the buff spell will cancel if the caster leaves the game. | Boolean | false | no |
| `spell-on-end` | [Sub-spell](Spell-chaining#sub-spells) that will be cast whenever the buff spell reaches the end of its duration. | String | null | no |
| `spell-on-cost` | [Sub-spell](Spell-chaining#sub-spells) that will be cast whenever the buff spell tries to charge cost. | String | null | no |

## Uses:

Most buff spells have special events which define when a buff **Use** happened. Some buffs, like `DummySpell`, don't. The below options can be used to configure how buff Uses behave. You can use **Uses**, for example, to make the buff last forever (`duration: 0`), but end after it depletes its uses.

| Option | Description | Variable Type | Default Value |
|--------|-------------|---------------|---------------|
| `use-cost` | A string list of [reagents](Other-Data-Types#reagents) required for the buff to remain active. The cost will be charged only when the buff spell's **Uses** is incremented. | String List | null |
| `use-cost-interval` | Interval defines after how many **Uses** the spell can charge `use-cost`. | Integer | 0 |
| `num-uses` | Number of **Uses** before the buff spell expires. | Integer | 0 |
| `spell-on-use-increment` | [Sub-spell](Spell-chaining#sub-spells) that will be cast whenever the buff spell **Uses** have been incremented (depends on the buff spell type). This spell will be cast once even if `num-uses` is set to 0. | String | null |

