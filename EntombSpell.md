[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/EntombSpell.java)

```yml
spell-class: ".targeted.EntombSpell"
```

# Description:

Targeted Spell. Entombs the target

# Configuration Options:

| Option | Description | Default Value |
|---|---|---|
| `block-type` | [Block material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) used for the tomb. | glass |
| `duration` | Duration of the entomb (in ticks). | 20 |
| `allow-breaking` | If the target is allowed to break the tomb. | true |
| `close-top-and-bottom` | Determines if the top and bottom of the tomb are open or not. | true |
| `block-destroy-message` | Message to send when someone tries to break the entomb. | "" |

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
