# Block Data:

Block data is a pair of [Material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) and its possible [block states](https://minecraft.fandom.com/wiki/Block_states). The material part is case insensitive, meaning it could be lowercase. Format:
```yml
material[state_1=value_1, state_2=value_2, ...]
```

## Examples:

```yml
# without state
block: "stone"
# with state
block: "quartz_stairs[waterlogged=true]"
```



---
# Attributes:

* A list of strings representing attribute modifications.
* Format: `<attribute> <value> [operation]`.
* Attributes can be any case and are as listed [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/attribute/Attribute.html).
* Operations can also be any case, are as listed [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/attribute/AttributeModifier.Operation.html), and are by default `add_number`.
* When defined on [[Magic Items]] or [[ConjureSpell]], you can also add a [`[slot]`](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/inventory/EquipmentSlot.html) after `[operation]`, which by default applies the attribute modifier to all slot types.
* Spells that resolve attributes at cast time (e.g. [[ConjureSpell]], [[Entity-Edit-Spell]], [[Minion-Spell]], [[SpawnEntitySpell]]) support [[expressions\|Expression]] on each token.

## Example:

```yml
attributes:
    - movement_speed 1 add_number
```



---
# Reagents:

* Costs represent a string list of reagents of the spell.
* Follows format: `<type> <data>`
* `type` can be: `health`, `mana`, `hunger`, `experience`, `levels`, `variable`, `durability`, `money` (if Vault plugin is present), or `itementity`.
* For `type` `durability` a specific magic item can be specified after the amount. This will cause it to check that magic item in your inventory, instead of substract durability from your main hand.
* For `type` `itementity` the format is:  
  `itementity <itemName> [amount] [radius] [blockMaterial] [distance]`  
  where:
  * `itemName` is a required [[Cast Items]] identifier (magic item name or inline item data).
  * `amount` is the total number of matching items required across all nearby item entities (defaults to `1`).
  * `radius` is the search radius around the caster in blocks (defaults to `3`).
  * `blockMaterial` (optional) is a block type; only item entities standing in or near this block type are counted.
  * `distance` (optional, integer, default `0`) controls how far to search vertically for `blockMaterial` from the item's block:  
    * `>= 0`: look from the item’s block downwards up to `distance` blocks.  
    * `< 0`: look from the item’s block upwards up to `abs(distance)` blocks.
* `data` for all types should be the quantity required (double value, 1 by default), except for `variable` where it should be the variable name before quantity. (e.g. `variable varName 10`)
* You can also require items as costs. Format for that is `<item> <quantity>`, where `item` should follow [[Cast Items]] format, and quantity is 1 by default.
* Multiple costs can be specified on the same line, with pipe separators ('|'). This is an "or" statement.



---
# Projectile types:

One of:
- `arrow`
- `dragonfireball`
- `egg`
- `enderpearl`
- `fireball`
- `fishhook`
- `largefireball`
- `lingeringpotion`
- `llamaspit`
- `shulkerbullet`
- `smallfireball`
- `snowball`
- `spectralarrow`
- `splashpotion`
- `thrownexpbottle`
- `thrownpotion`
- `tippedarrow`
- `trident`
- `witherskull`
