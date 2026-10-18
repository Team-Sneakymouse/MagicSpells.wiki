[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/DrainlifeSpell.java)

```yml
spell-class: ".targeted.DrainlifeSpell"
```

# Description
Spell used to drain resources from the target.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `take-type` | What to take from the target: `health`, `mana`, `hunger`, or `experience`. | String | `health` | no |
| `give-type` | What to give the caster (same valid values as `take-type`). | String | `health` | no |
| `spell-damage-type` | Custom damage type for use with resist spells. | String | `""` | no |
| `take-amt` | Amount to take from the target. | Double | `2` | yes |
| `give-amt` | Amount to give the caster. | Double | `2` | yes |
| `animation-speed` | Animation speed; smaller is faster. | Integer | `2` | yes |
| `instant` | If `true`, the caster receives the effect immediately; if `false`, waits for the animation. | Boolean | `true` | no |
| `ignore-armor` | Whether taken health ignores armor. | Boolean | `false` | no |
| `check-plugins` | Whether to check other plugins for PvP restrictions. | Boolean | `true` | no |
| `show-spell-effect` | Whether to show the animated smoke from target to caster. | Boolean | `true` | no |
| `power-affects-amount` | Whether spell power multiplies `take-amt` / `give-amt`. | Boolean | `true` | yes |
| `avoid-damage-modification` | Whether other spells should not modify this damage. | Boolean | `true` | no |
| `spell-on-animation` | [Sub-spell](Spell-chaining#sub-spells) cast when the animation reaches the caster. | String | `""` | no |
| `damage-type` | [Damage cause](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/entity/EntityDamageEvent.DamageCause.html). | String | `MAGIC` | no |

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
