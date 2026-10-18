[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/PhaseSpell.java)

```yml
spell-class: ".instant.PhaseSpell"
```

# Description
Targeted Spell. Phase through blocks.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `phasable-blocks` | A list of [block types](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) that can be phased through. If this option is empty or left out, all blocks can be phased through. | null | no |
| `non-phasable-blocks` | A list of [block types](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) that cannot be phased through. | null | no |
| `max-distance` | The maximum distance the caster can travel through solid matter to reach open air. This includes the distance leading up to the wall (the range). | 15 | yes |
| `power-affects-max-distance` | Whether spell power multiplies `max-distance`. | true | yes |
| `str-cant-phase` | The message that appears if the spell fails. | Unable to find place to phase to. | no |

# Spell Default:

```yml
phase:
    spell-class: ".instant.PhaseSpell"
    name: phase
    spell-icon: diamond
    description: Phase through solid matter.
    cast-item: stick
    cooldown: 10
    range: 5
    max-distance: 15
    phasable-blocks: []
    cost:
        - mana 15
    str-cost: 15 mana
    str-cant-phase: Unable to find place to phase to.
```
