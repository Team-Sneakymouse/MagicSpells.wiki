[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/RepairSpell.java)

```yml
spell-class: ".instant.RepairSpell"
```

# Description
Instant Spell that repairs durability on items and armor.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `repair-amount` | How much durability to restore. | 300 | yes |
| `to-repair` | A list of inventory slots to repair. Valid values: `held`, `hotbar`, `inventory`, `helmet`, `chestplate`, `leggings`, `boots`. | `[held]` | no |
| `ignore-items` | A list of [item types](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to ignore. | null | no |
| `allowed-items` | A list of [item types](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to repair. If empty/null, all items are allowed (except those in `ignore-items`). | null | no |
| `str-nothing-to-repair` | The message that appears when there is nothing to repair. | Nothing to repair. | no |

# Example:

```yml
repair:
    spell-class: ".instant.RepairSpell"
    name: repair
    description: Repairs your gear.
    cast-item: book
    cooldown: 120
    repair-amount: 300
    to-repair:
        - held
        - hotbar
        - inventory
        - helmet
        - chestplate
        - leggings
        - boots
    ignore-items:
        - flint_and_steel
        - fishing_rod
    cost:
        - mana 50
        - iron_ingot 2
    str-cost: 50 mana and 2 iron bars
    str-cast-self: You've repaired your gear!
    str-nothing-to-repair: You have nothing to repair.
```
