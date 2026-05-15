[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/buff/HasteSpell.java)

```yml
spell-class: ".buff.HasteSpell"
```

# Targeting:
This spell can only be cast by/on players.

# Description:
A buff spell that heavily increases the player's sprint speed.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the player activates sprint.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `effect-strength` | How strong the speed granted is. | 3 |
| `boost-duration` | The maximum amount of time the speed effect lasts before it expires (in ticks), even if the player is still sprinting. | 300 |
| `acceleration-amount` | Amount of accelerations. | 0 |
| `acceleration-delay` | Start delay before the first acceleration. | 0 |
| `acceleration-increase` | Speed increase per acceleration. | 0 |
| `acceleration-interval` | Interval before each acceleration. | 0 |
| `hidden` | Toggles particle visibility. | false |
| `power-affects-strength` | Self explanatory. | true |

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
