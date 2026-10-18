[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/HasteSpell.java)

```yml
spell-class: ".buff.HasteSpell"
```

# Targeting:
This spell can only be cast by/on players.

# Description
A buff spell that heavily increases the player's sprint speed.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the player activates sprint.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `effect-strength` | How strong the speed granted is. | 3 | yes |
| `boost-duration` | The maximum amount of time the speed effect lasts before it expires (in ticks), even if the player is still sprinting. | 300 | yes |
| `acceleration-delay` | Start delay before the first acceleration, in ticks. | 0 | yes |
| `acceleration-amount` | Amount of accelerations. | 0 | yes |
| `acceleration-increase` | Speed increase per acceleration. | 0 | yes |
| `acceleration-interval` | Interval before each acceleration, in ticks. | 0 | yes |
| `hidden` | Whether the potion effect particles are hidden. | false | no |
| `power-affects-strength` | Whether spell power affects effect strength. | true | yes |

> This is **HasteSpell** (sprint speed). For cast-time/cooldown haste see [[Spell-Haste-Spell]].

# Example:
```yaml
haste:
    spell-class: ".buff.HasteSpell"
    effect-strength: 3
    boost-duration: 300
    duration: 60
    cost:
        - 331 3
    str-cost: 3 redstone
    str-cast-self: You gain unnatural speed!
    str-cast-others: "%a gains unnatural speed!"
    str-fade: You lose your unnatural speed.
```
