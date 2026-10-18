[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/BuildSpell.java)

```yml
spell-class: ".targeted.BuildSpell"
```

# Description
Targeted location spell that allows a player to build blocks from a distance, using blocks from a configurable location in their inventory (the first hotbar slot by default).

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `slot` | Inventory slot to take blocks from. | `0` | yes |
| `consume-block` | Whether to use up the blocks in the defined slot. | `true` | no |
| `check-plugins` | Whether to check plugins for block build permissions. | `true` | no |
| `show-effect` | Whether to use the block-breaking effect as a spell animation. | `true` | no |
| `allowed-types` | List of [block materials](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) that can be built. If omitted, defaults to grass block, stone, and dirt. | `grass_block`, `stone`, `dirt` | no |
| `str-cant-build` | Message when a player can't build (plugin block or no target). | `You can't build there.` | no |
| `str-invalid-block` | Message when the block is not in `allowed-types`. | `You can't build that block.` | no |

# Example:

```yml
build:
    spell-class: ".targeted.BuildSpell"
    name: build
    cooldown: 2
    cast-item: stick
    description: Build blocks from far away.
    range: 25
    slot: 0
    consume-block: true
    check-plugins: true
    allowed-types:
        - grass_block
        - stone
        - dirt
    cost:
        - mana 5
    str-cost: 5 mana
    str-invalid-block: You can't build that block.
    str-cant-build: You can't build there.
```
