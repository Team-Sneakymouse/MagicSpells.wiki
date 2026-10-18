[(Source Code)](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/TotemSpell.java)

```yml
spell-class: ".targeted.TotemSpell"
```

# Description
Totem spell spawns an armor stand which can pulse spells.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `main-hand` | Item in the main hand. | "" | no |
| `off-hand` | Item in the off-hand. | "" | no |
| `helmet` | Helmet item. | "" | no |
| `chestplate` | Chestplate item. | "" | no |
| `leggings` | Leggings item. | "" | no |
| `boots` | Boots item. | "" | no |
| `y-offset` | Vertical offset for the totem spawn location. | 0 | yes |
| `interval` | Time in ticks between each spell cast the totem makes. | 30 | no |
| `max-duration` | Maximum lifetime of the totem in ticks. `0` means no max-duration limit beyond pulses/distance. | 0 | yes |
| `total-pulses` | How many times the totem should attempt to cast its spells before expiring. | 5 | yes |
| `cap-per-player` | How many totems each player can have at once. | 10 | no |
| `max-distance` | Maximum blocks the player can be from their totem before it vanishes. | 30 | yes |
| `marker` | When true, the armor stand's hitbox is set to 0 and interaction is disabled. | false | no |
| `gravity` | Should gravity be applied to the armor stand? | false | no |
| `visible` | Should the armor stand be visible? | true | no |
| `targetable` | Should the armor stand be targetable? | true | no |
| `totem-name-visible` | Toggles visibility of the custom name. | true | no |
| `only-count-on-success` | If true, only successfully cast spells count towards `total-pulses`. | false | no |
| `center-stand` | Whether to center the armor stand on the block. | true | no |
| `allow-caster-target` | Whether the caster should be able to target the totem with spells. | false | no |
| `silenced` | Whether the armor stand is silenced. | false | no |
| `str-at-cap` | Message when the player already has the maximum amount of totems. | "You have too many effects at once." | no |
| `totem-name` | The entity's custom name. Supports variable replacement. | "" | no |
| `spells` | [Sub-spell](Spell-chaining#sub-spells) list to pulse through. | null | no |
| `spell-on-break` | [Sub-spell](Spell-chaining#sub-spells) cast if the totem is broken. | "" | no |
| `spell-on-spawn` | [Sub-spell](Spell-chaining#sub-spells) cast when the totem spawns. | null | no |

# Example:

```yaml
Totem:
    spell-class: ".targeted.TotemSpell"
    range: 3
    cooldown: 12
    total-pulses: 2
    interval: 5
    max-distance: 500
    helmet: GLASS
    totem-name: "&6Totem of Pain"
    only-count-on-success: true
    cap-per-player: 2
    spells:
        - AOE_TOTEM
```
