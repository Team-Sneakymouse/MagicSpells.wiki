[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/PainSpell.java)

```yml
spell-class: ".targeted.PainSpell"
```

# Description
Damage spell that deals direct damage to the target.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `spell-damage-type` | This is a custom damage type which can be used together with the resist spell. It's very optional. | String | "" | no |
| `damage-type` | Defines the [damage cause](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/entity/EntityDamageEvent.DamageCause.html) of this spell. | String | `MAGIC` | no |
| `damage` | How much damage should be dealt to. | Double | `4` | yes |
| `ignore-armor` | Whether or not the spell should ignore armor that the target is wearing, ignores resistance as well. | Boolean | `false` | yes |
| `check-plugins` | Checks if plugins are enabled for certain things. | Boolean | `true` | yes |
| `power-affects-damage` | Whether spell power multiplies damage. | Boolean | `true` | yes |
| `avoid-damage-modification` | Defines if the spell should avoid damage modification. | Boolean | `true` | yes |
| `try-avoiding-anticheat-plugins` | Bypasses Anti-Cheat if necessary. | Boolean | `false` | yes |

# Example:

```yaml
pain:
    spell-class: ".targeted.PainSpell"
    name: pain
    spell-icon: bone
    description: Cause your enemy pain.
    cast-item: blaze_rod
    cooldown: 5
    damage: 4
    range: 15
    ignore-armor: false
    can-target: players,monsters
    check-plugins: true
    cost:
        - mana 10
        - health 1
    str-cost: 10 mana and a half heart
    str-no-target: No target found.
```
