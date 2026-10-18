[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/DotSpell.java)

```yml
spell-class: ".targeted.DotSpell"
```

# Description
A targeted spell that deals damage over time to a specified target.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Type | Default Value | ConfigData |
|---|---|---|---|---|
| `delay` | Delay before the first damage tick (server ticks). | Integer | `1` | yes |
| `interval` | Interval between damage ticks (server ticks). | Integer | `20` | yes |
| `duration` | Total duration (server ticks). | Integer | `200` | yes |
| `damage` | Damage per tick. | Double | `2` | yes |
| `ignore-armor` | Whether damage ignores armor. | Boolean | `false` | yes |
| `check-plugins` | Whether to check other plugins for PvP restrictions. | Boolean | `true` | yes |
| `power-affects-damage` | Whether spell power multiplies `damage`. | Boolean | `true` | yes |
| `avoid-damage-modification` | Whether other spells should not modify this damage. | Boolean | `true` | yes |
| `try-avoiding-anticheat-plugins` | Whether to try avoiding anticheat interference with damage application. | Boolean | `false` | yes |
| `spell-damage-type` | Custom damage type for use with resist spells. | String | `""` | no |
| `damage-type` | [Damage cause](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/entity/EntityDamageEvent.DamageCause.html). | String | `MAGIC` | no |

# Example:

```yaml
dot:
    spell-class: ".targeted.DotSpell"
    damage: 1
    delay: 10
    interval: 10
    duration: 60
    spell-damage-type: CONTACT
```
