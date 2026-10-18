[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/EntombSpell.java)

```yml
spell-class: ".targeted.EntombSpell"
```

# Description
Targeted Spell. Entombs the target

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `block-type` | [Block material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) used for the tomb. | `glass` | no |
| `duration` | Duration of the entomb (in ticks). | `20` | yes |
| `allow-breaking` | Whether the tomb blocks can be broken. | `true` | no |
| `close-top-and-bottom` | Whether the top and bottom of the tomb are closed. | `true` | no |
| `block-destroy-message` | Message sent when someone tries to break the tomb. | `""` | no |

# Spell Default:

```yaml
Entomb: 
    spell-class: ".targeted.EntombSpell"
    name: Entomb
    cast-item: stick
    cooldown: 20
    allow-breaking: false
    block-type: stone
    duration: 120
    str-cast-target: "%a has entombed you."
```
