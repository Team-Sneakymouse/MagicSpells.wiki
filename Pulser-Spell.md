[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/PulserSpell.java)

```yml
spell-class: ".targeted.PulserSpell"
```

# Description
A targeted spell creates a block at the targeted location, which then casts spells.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `block-type` | The [type of block](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) the pulser will be. | `DIAMOND_BLOCK` | no |
| `y-offset` | The vertical offset to place the pulser block. | `0` | yes |
| `interval` | The time in ticks between each spellcast the pulser makes. | `30` | no |
| `total-pulses` | How many times the pulser should attempt to cast its spells before expiring. | `5` | yes |
| `cap-per-player` | How many pulsers each player can have at once. | `10` | no |
| `max-distance` | The maximum amount of blocks the player can be from their pulser block before it vanishes. | `30` | yes |
| `check-face` | Whether to check the block face when placing. | `true` | no |
| `unbreakable` | Should the pulser block be unbreakable? | `false` | no |
| `only-count-on-success` | If true, only successfully casted spells (requiring targets, as an example) will count towards `total-pulses`. Useful in making trap-style spells. | `false` | no |
| `cancel-on-death` | Should the pulser end when the caster dies? | `true` | no |
| `spells` | The [sub-spells](Spell-chaining#sub-spells) the pulser should cast. Must be able to target a radius or the ground. | `null` | no |
| `spells-on-right-click` | The [sub-spells](Spell-chaining#sub-spells) that will be cast when the pulser is right-clicked. This will use up a pulse. | `null` | no |
| `spells-on-place` | The [sub-spells](Spell-chaining#sub-spells) that will be cast when the pulser is placed. | `null` | no |
| `spell-on-break` | [Sub-spell](Spell-chaining#sub-spells) the pulser should cast if it is broken. | "" | no |
| `str-at-cap` | String message for if the player has the maximum amount of pulsers out already. | You have too many effects at once. | no |

# Example:

```yaml
HunterTrap:
    spell-class: ".targeted.PulserSpell"
    cooldown: 12
    range: 3
    total-pulses: 2
    interval: 5
    max-distance: 500
    block-type: gray_carpet
    only-count-on-success: true
    str-modifier-failed: "The trap can only be placed below your feet!"
    str-at-cap: "You can only control 2 traps at once!"
    cap-per-player: 2
    modifiers:
        - pitchabove 70 required
    spells:
        - trapAoe
trapAoe:
    spell-class: ".targeted.AreaEffectSpell"
    horizontal-radius: 2
    vertical-radius: 1
    can-target: players,nonplayers
    spells:
        - trapEntomb
trapEntomb:
    spell-class: ".targeted.EntombSpell"
    can-target: players,nonplayers
    block-type: cobweb
    duration: 30
```
