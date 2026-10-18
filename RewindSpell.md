[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/RewindSpell.java)

```yml
spell-class: ".targeted.RewindSpell"
```

# Description
A targeted spell that rewinds the targeted entity in time after a set delay.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `tick-interval` | Interval between saving location (in ticks). | 4 | yes |
| `start-duration` | Duration of saving the locations (in ticks). | 200 | yes |
| `rewind-interval` | Interval between rewinding to the locations (in ticks). | 2 | yes |
| `special-effect-interval` | Interval between playing special effects. | 5 | yes |
| `delayed-effect-interval` | Interval between playing delayed effects. | 5 | yes |
| `rewind-mana` | Should the spell rewind mana? | false | no |
| `rewind-health` | Should the spell rewind health? | true | no |
| `allow-force-rewind` | Is the caster allowed to rewind themself faster? | true | no |
| `spell-on-rewind` | [Sub-spell](Spell-chaining#sub-spells) to cast once the rewind begins. | "" | no |

# Example:

```yaml
rewind:
    spell-class: ".targeted.RewindSpell"
    target-self: true
    tick-interval: 4
    start-duration: 200
    rewind-interval: 2
    special-effect-interval: 4
    delayed-effect-interval: 4
```
