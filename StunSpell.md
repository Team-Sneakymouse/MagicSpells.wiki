[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/StunSpell.java)

```yml
spell-class: ".targeted.StunSpell"
```

# Description
A targeted spell that stuns the target both from moving and looking around.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `interval` | Interval of applying the stun, in server ticks. | 5 | no |
| `duration` | Duration of the stun in server ticks. | 200 | yes |
| `stun-body` | Whether the stun should freeze the target's body movement. | true | no |
| `stun-monitor` | Whether the stun should freeze the target's look/monitor movement. | true | no |
| `use-target-location` | If true, the target is held at the location where they were targeted; if false, at the location they moved from. | true | no |
| `power-affects-duration` | Whether spell power affects duration. | true | yes |

# Example:

```yaml
Stun:
    spell-class: ".targeted.StunSpell"
    cast-item: stick
    duration: 120
    interval: 5
    str-cast-target: "%a has stunned you."
    str-cast-self: "You have stunned %t."
```
