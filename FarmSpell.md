[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/FarmSpell.java)

```yml
spell-class: ".targeted.FarmSpell"
```

# Description
Targeted Spell. Make crops grow around the target location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `crop-type` | [Crop material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to plant if farmland is empty. | `wheat` | no |
| `radius` | Growth radius. | `3` | yes |
| `growth` | Growth stages to apply. | `1` | yes |
| `targeted` | If `false`, uses the caster's location instead of a targeted location. | `false` | no |
| `requires-farmland` | If `true`, crops are only grown/planted on valid farmland. | `true` | no |
| `grow-wart` | Whether the spell grows nether wart. | `false` | no |
| `grow-wheat` | Whether the spell grows wheat. | `true` | no |
| `grow-carrots` | Whether the spell grows carrots. | `true` | no |
| `grow-potatoes` | Whether the spell grows potatoes. | `true` | no |
| `grow-beetroot` | Whether the spell grows beetroot. | `false` | no |
| `grow-pitcher-plants` | Whether the spell grows pitcher plants. | `true` | no |
| `power-affects-radius` | Whether spell power multiplies `radius`. | `true` | yes |
| `resolve-growth-per-crop` | Resolve `growth` per crop instead of once per cast. | `false` | no |

# Spell Default:

```yaml
farm:
    spell-class: ".targeted.FarmSpell"
    name: farm
    spell-icon: wheat_seeds
    cast-item: book
    description: Make crops grow nearby.
    cooldown: 10
    radius: 3
    growth: 1
    targeted: false
    cost:
        - mana 75
        - wheat_seeds 2
    str-cost: 75 mana and 2 wheat seeds
    str-cast-self: The crops around you grow quickly.
    str-no-target: There are no crops nearby.
```
