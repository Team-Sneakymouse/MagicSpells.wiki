[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/ChainSpell.java)

```yml
spell-class: ".targeted.ChainSpell"
```

# Description:

A targeted spell that will bounce from target to target.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `spell` | [Sub-spell](Spell-chaining#sub-spells) to cast on each target. | heal |
| `bounces` | Number of times this spell should bounce. | 3 |
| `interval` | The interval between bounces, in server ticks. | 10 |
| `bounce-range` | How far to look for a bounce target. | 8 |

# Example:

```yaml
firechain:
    spell-class: ".targeted.ChainSpell"
    spell: pain
    bounces: 5
    bounce-range: 30
    interval: 10
    target-players: false
    target-non-players: true
    effects:
        eff1:
            position: line
            effect: particles
            particle-name: REDSTONE
            horiz-spread: 0.1
            vert-spread: 0.1
            color: FF0000
            count: 25
```
