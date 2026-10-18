[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/WindglideSpell.java)

```yml
spell-class: ".buff.WindglideSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
Elytra flight without visible elytra.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment on `interval`.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `spell` | [Sub-spell](Spell-chaining#sub-spells) cast on the interval while gliding. | `""` | no |
| `collision-spell` | [Sub-spell](Spell-chaining#sub-spells) cast when the caster collides with a block. | `""` | no |
| `block-collision-dmg` | Whether block-collision damage should be cancelled. | true | no |
| `cancel-on-collision` | Whether the buff cancels on block collision. | false | no |
| `height` | Vertical component applied while gliding (sink/rise). | 0 | yes |
| `velocity` | How fast the player moves while gliding. | 20 | yes |
| `interval` | Ticks between velocity/spell application. | 4 | no |

# Example:
```yaml
Windglide:
    spell-class: ".buff.WindglideSpell"
    duration: 20
    block-collision-dmg: true
    cancel-on-collision: true
    velocity: 10
    height: 0
    #spell: targetedspell1
    #collision-spell: targetedspell2
```
