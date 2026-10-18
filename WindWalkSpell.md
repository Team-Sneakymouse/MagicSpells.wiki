[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/WindwalkSpell.java)

```yml
spell-class: ".buff.WindwalkSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
This spell lets the caster fly through the air, which works the same as creative mode flying.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment every 20 ticks - hardcoded.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `max-y` | Maximum world Y the player can fly to. | 260 | yes |
| `max-altitude` | Maximum altitude (blocks above ground) the player can fly. | 100 | yes |
| `enable-max-y` | Whether the `max-y` limit is enforced. | true | no |
| `fly-speed` | The speed the player flies. | 0.1 | yes |
| `launch-speed` | If greater than zero, the caster is thrown into the air on cast. | 1 | yes |
| `always-fly` | Whether flight stays forced on while the buff is active. | false | no |
| `cancel-on-land` | Whether the wind walk effect is cancelled upon landing. | true | no |

# Spell Default:
```yaml
Windwalk:
    spell-class: ".buff.WindwalkSpell"
    name: Windwalk
    enabled: true
    cast-item: stick
    fly-speed: 0.1
    launch-speed: 1
    cancel-on-land: false
    cancel-on-logout: true
    cancel-on-teleport: true
    duration: 10
```
