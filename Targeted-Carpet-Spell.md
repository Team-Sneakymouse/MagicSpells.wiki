[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/CarpetSpell.java)

```yml
spell-class: ".targeted.CarpetSpell"
```

# Description
Summon a carpet at the targeted block. When the carpet is temporary (`duration` > 0, `remove-on-touch`, or `spell-on-touch`), blocks are tracked by the Altered Block Manager and restored to their previous state on expire / touch / [[UndoSpell]], rather than always becoming air.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `block` | [Block material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) the platform is made of. | `white_carpet` | no |
| `radius` | Radius of the platform (in blocks). | `1` | yes |
| `duration` | Duration of the platform (in ticks). `0` means permanent until otherwise removed. | `0` | yes |
| `touch-check-interval` | How often to check for players touching the carpet (in ticks). | `3` | no |
| `circle` | Whether the carpet forms a circle. | `false` | no |
| `remove-on-touch` | Whether carpet blocks disappear when touched. | `true` | no |
| `power-affects-radius` | Whether spell power multiplies `radius`. | `true` | yes |
| `spell-on-touch` | [Sub-spell](Spell-chaining#sub-spells) to cast when someone touches the carpet. | `""` | no |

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
