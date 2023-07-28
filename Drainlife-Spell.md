[Source Code](https://github.com/MomoPewpew/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/DrainlifeSpell.java)

```yml
spell-class: ".targeted.DrainlifeSpell"
```

# Description:

Spell used to drain resources from the target.

# Configuration:

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `take-type` | Valid values: `health`, `mana`, `hunger`, `experience`. | String | `health` |
| `give-type` | What should be given to the caster. | String | `health` |
| `spell-damage-type` | This is a custom damage type which can be used together with the resist spell. It's very optional. | String | Empty |
| `take-amt` | Amount to take from the target. | Float | `2` |
| `give-amt` | The amount to give to the caster. | Float | `2` |
| `animation-speed` | The speed of the spell effect. A smaller number is faster. | Integer | `2` |
| `instant` | Defines if the caster should receive the effect instantly or wait until the animation brings them to the caster. | Boolean | `true` |
| `ignore-armor` | Ignores armor. | Boolean | `true` |
| `check-plugins` | Whether to attempt to check other plugins for PvP restrictions. | Boolean | `true` |
| `show-spell-effect` | Whether to show the animated smoke moving from target to caster. | Boolean | `true` |
| `avoid-damage-modification` | Whether the damage of this spell shouldn't be modified by any spells. | Boolean | `true` |
| `spell-on-animation` | [Sub-spell](Spell-chaining#sub-spells) to cast when the animation reaches the caster. | String | Empty |
| `damage-type` | Defines the [damage cause](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/entity/EntityDamageEvent.DamageCause.html) of this spell. | String | `ENTITY_ATTACK` |

# Example:
```yaml
drainlife:
    spell-class: ".targeted.DrainlifeSpell"
    name: drainlife
    spell-icon: ghast_tear
    description: Drain life from your enemy and give it to you.
    cast-item: blaze_rod
    cooldown: 5
    range: 15
    take-type: health
    take-amt: 2
    give-type: health
    give-amt: 2
    animation-speed: 2
    ignore-armor: false
    instant: false
    can-target: players,monsters
    check-plugins: true
    cost:
        - mana 10
    str-cost: 10 mana
    str-cast-self: You drain life from your enemy.
    str-no-target: No target found.
    effects:
        eff1:
            position: special
            effect: particles
            height-offset: 1
            particle-name: redstone
            color: FF0000
            horiz-spread: 0.25
            vert-spread: 0.25
            count: 10
```
