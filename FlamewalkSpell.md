[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/buff/FlamewalkSpell.java)

```yml
spell-class: ".buff.FlamewalkSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description:
A buff spell that lights nearby targets on fire.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment on `tick-interval`.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `radius` | The area of effect to light things on fire from. | 8 |
| `fire-ticks` | How long the fire should last, in ticks. | 80 |
| `tick-interval` | How often to set new fires. | 100 |
| `check-plugins` | Self-explanatory. | true |
| `power-affects-fire-ticks` | Self-explanatory. | true |

# Example:
```yaml
Flamewalk:
    spell-class: ".buff.FlamewalkSpell"
    radius: 8
    fire-ticks: 80
    tick-interval: 100
```
