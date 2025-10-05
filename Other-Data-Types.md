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
* When defined on [[Magic Items]], you can also add a [`[slot]`](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/inventory/EquipmentSlot.html) after `[operation]`, which by default applies the attribute modifier to all slot types.

## Example:

```yml
attributes:
    - movement_speed 1 add_number
```



---
# Reagents:

* Costs represent a string list of reagents of the spell.
* Follows format: `<type> <data>`
* `type` can be: `health`, `mana`, `hunger`, `experience`, `levels`, `variable`, `durability`, or `money` (if Vault plugin is present).
* For `type` `durability` a specific magic item can be specified after the amount. This will cause it to check that magic item in your inventory, instead of substract durability from your main hand.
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
