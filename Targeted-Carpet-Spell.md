[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/CarpetSpell.java)

```yml
spell-class: ".targeted.CarpetSpell"
```

# Description:

Summon a carpet at the targeted block.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `block` | [Block material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) the platform is made of. | `white_carpet` |
| `radius` | Radius of the platform (in blocks). | `1` |
| `duration` | Duration of the platform (int ticks). | `0` |
| `touch-check-interval` | How often should it check players touching the carpet? (int ticks) | `3` |
| `circle` | Whether the carpets should form a circle. | `false` |
| `remove-on-touch` | Whether the carpets should disappear when someone touches it. | `true` |
| `power-affects-radius` | Self-explanatory. | `true` |
| `spell-on-touch` | [Sub-spell](Spell-chaining#sub-spells) to cast when someone touches the carpet. | `""` |

# Example:

```yml
carpet:
    spell-class: ".targeted.CarpetSpell"
    range: 100
    block: white_carpet
    radius: 2
    duration: 200
    touch-check-interval: 20
    remove-on-touch: true
    circle: true
```
