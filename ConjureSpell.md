[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ConjureSpell.java)

```yml
spell-class: ".instant.ConjureSpell"
```

# Description
Spawns items in different ways.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `delay` | The delay between casting the spell and the item(s) being conjured. | -1 | yes |
| `pickup-delay` | If add-to-inventory is set to false, this will determine the pickup delay in server ticks. | 0 | yes |
| `required-slot` | Forces a conjured item to appear in this slot if "add-to-inventory" is set to true. Works even if other items are in the slot. | -1 | yes |
| `preferred-slot` | Forces a conjured item to appear in this slot, if "add-to-inventory" is set to true, and no other items are in the slot. | -1 | yes |
| `expiration` | Item expiration overlay in milliseconds. Applied to every conjured stack in addition to any `expiration` on the [[Magic Items]] definition; when set here, this value overrides an existing expiry timer on the stack. | 0 | yes |
| `random-velocity` | If "add-to-inventory" is false and this is greater than 0, the item(s) will spawn with this velocity in a random direction. | 0 | yes |
| `soulbound` | Whether conjured item(s) should be soulbound to the caster. Applied as an overlay: stacks gain soulbound behavior even when the magic item definition does not define it; when both are set, the caster becomes the owner. | false | no |
| `offhand` | Whether or not the item should appear in the offhand slot if "add-to-inventory" is set to true. | false | yes |
| `auto-equip` | Whether to attempt to automatically equip armor. This will not replace armor if the player is already wearing something. | false | no |
| `stack-existing` | If true, conjured item(s) will be placed into existing stacks of the item. | true | no |
| `gravity` | If "add-to-inventory" is false and this is set to false, the item(s) will be unaffected by gravity. | true | no |
| `add-to-inventory` | If this is true, conjured items will be added directly to the caster's inventory. If this is false, they will be dropped at the caster's feet. | false | yes |
| `add-to-bag-of-holding` | Soft dependency on [SneakyBagOfHolding](https://github.com/Team-Sneakymouse/SneakyBagOfHolding). When `true` and that plugin is present, conjured items that are registered in the bag and have **autopickup enabled** for the player go into bag storage first (capacity permitting), then any remainder uses ender chest / inventory / drop as configured. If the plugin is missing, this option is ignored. A full stack must fit across bag + other destinations (or be dropped when dropping is allowed); otherwise that item is not conjured and nothing is written to the bag for it. When at least one item is deposited to the bag, MagicSpells plays the same pickup feedback as bag autopickup (WITCH particles + the bag plugin's `settings.sounds.pickup` sound). | true | yes |
| `add-to-ender-chest` | Whether or not to add the conjured item(s) to the caster's ender chest. | false | yes |
| `ignore-max-stack-size` | Whether the spell should ignore max stack size for the conjured item. | false | no |
| `power-affects-chance` | Whether the spell power affects the chance that items will drop. | true | yes |
| `drop-if-inventory-full` | If add-to-inventory is true but the inventory is full, the item will be dropped at the player's feet if this is true. Otherwise, the item will not be conjured. | true | yes |
| `power-affects-quantity` | Whether the spell power affects the number of items dropped. | false | yes |
| `force-update-inventory` | Whether the spell should force an inventory update. | true | no |
| `calculate-drops-individually` | If this is true, each drop will be handled individually, meaning its random chance will be calculated separately, and it will be possible for everything to drop. If this is false, the drops will be handled together and it will assume that all of the chances add up to 100%, so only one of the items will drop. | true | no |
| `save-conjurer-name` | Whether the name of the conjurer should be stored in the conjured item's NBT tags. If the conjured item does not stack, then this is always true. | false | no |
| `safe-enchants` | If true, only valid enchantments for the item type are applied and levels are capped at the enchantment's maximum. If false, unsafe enchantments are used. | true | no |
| `items` | A list of item(s) that will be spawned. (See below for formatting information) | null | yes |
| `omit-selected-slot` | Whether the player's main hand slot should be omitted as a valid inventory space. | false | yes |
| `enchantments` | A list of enchantments applied to every conjured item. Format: `<enchantment> [level]`. Enchantment names are listed [here](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/enchantments/Enchantment.html). Level defaults to `1` if omitted. Enchantment levels support expressions via ConfigData. | null | yes |
| `attributes` | A list of [attribute modifiers](Other-Data-Types#attributes) applied to every conjured item. Format: `<attribute> <value> [operation] [slot]`. Attribute values support expressions via ConfigData. | null | yes |

## Enchantments:

Enchantments use the same format as [[EnchantSpell]]:

```yaml
enchantments:
    - sharpness 5
    - unbreaking 3
    - fire_aspect
safe-enchants: true
```

## Attributes:

Attributes use the same format as [[Magic Items]]:

```yaml
attributes:
    - generic.attack_damage 5 add_number hand
    - generic.max_health 4
    - movement_speed 0.1 add_scalar
```

* `operation` defaults to `add_number` if omitted.
* `slot` is optional and defaults to applying in all slots. Valid values are listed [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/inventory/EquipmentSlot.html).

See [[Other-Data-Types#attributes]] for more details.

## Item Formatting:

Each item in the list follows this format:

`itemtype quantitymin[-quantitymax] [chance%]`

You can also conjure scrolls and tomes using this format:

`SCROLL:scroll_spell_name:spell_name_to_put_on_scroll:uses`

`TOME:tome_spell_name:spell_name_to_put_on_tome:uses`

**Soulbound / expiration overlay:** Magic items can define `soulbound` and `expiration` in [[Magic Items]] (applied when the stack is created). This spell's `soulbound` and `expiration` options are applied **on top** of those definitions for every conjured stack. Use spell-level options to add or override behavior for a specific conjure spell without changing the shared magic item.

A few examples:

`331 5-7 = Five to seven redstone dust will drop`

`265 1-2 10% = There is a 10% chance for 1-2 iron bars to drop`

`351:4 1 10% = There is a 10% chance for 1 lapis to drop`

`SCROLL:scroll:blink:5 = A scroll with five charges of blink will drop`

`TOME:tome:leap:1 = A tome that teaches the leap spell will drop`

# Examples:

```yaml
conjure:
    spell-class: ".instant.ConjureSpell"
    name: conjure
    spell-icon: redstone
    description: Conjure some potion reagents.
    cast-item: book
    cooldown: 600
    power-affects-quantity: false
    power-affects-chance: true
    calculate-drops-individually: true
    auto-equip: false
    items:
        - redstone 1-2 25%
        - glistering_melon_slice 1 25%
        - magma_cream 1-2 25%
        - spider_eye 1-2 25%
    add-to-inventory: false
    str-cost: free
    str-cast-self: You have conjured some potion reagents!
```

```yaml
conjure_sword:
    spell-class: ".instant.ConjureSpell"
    name: Conjure Sword
    add-to-inventory: true
    safe-enchants: true
    enchantments:
        - sharpness 5
        - unbreaking 3
        - looting 2
    attributes:
        - generic.attack_damage 3 add_number hand
        - generic.attack_speed -0.2 add_number hand
    items:
        - diamond_sword 1
```

```yaml
conjure_boots:
    spell-class: ".instant.ConjureSpell"
    name: Conjure Boots
    add-to-inventory: true
    auto-equip: true
    safe-enchants: false
    enchantments:
        - depth_strider 3
        - soul_speed 3
    attributes:
        - generic.movement_speed 0.15 add_scalar feet
        - generic.armor 2 add_number feet
    items:
        - netherite_boots 1
```
