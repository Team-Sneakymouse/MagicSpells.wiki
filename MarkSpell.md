[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/MarkSpell.java)

```yml
spell-class: ".instant.MarkSpell"
```

# Description
Instant spell. Marks the caster's location, used with other spells.
While not officially a targeted spell, MarkSpell implements "TargetedLocationSpell" and can be cast in other targeted spells.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `permanent-marks` | Whether the marks are permanent. | true | no |
| `enable-default-marks` | Whether to enable default marks. | false | no |
| `use-as-respawn-location` | Whether the mark should be used as a respawn location. | false | no |
| `default-mark` | Location of the default mark, format: `world,x,y,z` or `world,x,y,z,yaw,pitch`. Only used when `enable-default-marks` is true. | world,0,0,0 | no |

# Example:

```yaml
mark:
    spell-class: ".instant.MarkSpell"
    name: mark
    cast-item: stick
    cooldown: 60
    description: Marks your location.
    permanent-marks: true
    cost:
        - mana 75
        - redstone 5
    str-cost: 75 mana, 5 redstone dust.
    str-cast-self: You have marked your location.
```
