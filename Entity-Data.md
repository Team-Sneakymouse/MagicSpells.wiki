**This section explains how to properly configure entity data section in spells.**

## Option index

Entity-specific rows in the matrix below say which options apply to each type.

| Option | One-liner |
|---|---|
| `size` | Size for slime / pufferfish / phantom / magma cube |
| `baby` | Spawn as baby (e.g. zombie) |
| `tamed` | Spawn tamed (e.g. wolf) |
| `angry` | Spawn angry (e.g. wolf) |
| `chested` | Spawn with chests (mule / donkey) |
| `powered` | Spawn powered (creeper) |
| `saddled` | Spawn with saddle (pig / horse variants) |
| `sheared` | Spawn sheared (sheep) |
| `material` | Material / held block / decor / falling block / item |
| `type` | Variant / profession / pattern / rabbit / parrot / fish pattern |
| `color` | Color (sheep, wolf collar, horse, llama, tropical fish base, …) |
| `pattern-color` | Tropical fish pattern color |
| `style` | Horse style |
| `entity` | Entity type string |
| `scoreboard-tags` | Scoreboard tags added on spawn |
| `glowing` | Glow outline |
| `visible-by-default` | Client visibility |

| Option | Description | Default Value |
|---|---|---|
| `size` | Sets the size of the entity (slime and pufferfish size) | 0 |
| `baby` | Spawns baby version of the entity | false |
| `tamed` | Spawns tamed version of the entity | false |
| `angry` | Spawns angry version of the entity | false |
| `chested` | Spawns chested version of the entity | false |
| `powered` | Spawns powered version of the entity | false |
| `saddled` | Spawns saddled version of the entity | false |
| `sheared` | Spawns sheared version of the entity | false |
| `material` | Defines the material. | "" |
| `type` | Defines entity type. | "" |
| `color` | Defines the entity color. | "" |
| `pattern-color` | Defines the pattern color. | "" |
| `style` | Defines the entity style | "" |
| `entity` | Defines the entity type | "" |
| `scoreboard-tags` | List of scoreboard tags applied when the entity is spawned. Each entry supports string expressions. | (empty) |
| `glowing` | Whether the entity glows. | (unset) |
| `visible-by-default` | Whether the entity is visible by default. | (unset) |

**Supported entities and how options affect them:**

| Entity | Options |
|---|---|
| `player` | - |
| `wither_skeleton` | - |
| `zombie_villager` | - |
| `creeper` | `powered` - makes the creeper powered |
| `villager` | `type` - sets the villager profession |
| `sheep` | `color` - sets the sheep color <br> `sheared` - makes the sheep sheared |
| `rabbit` | `type` - sets the rabbit type |
| `wolf` | `color` - sets the wolf's collar color <br> `tamed` - makes the wolf tamed <br> `angry` - makes the wolf angry |
| `pig` | saddled - makes the pig saddled |
| `iron_golem` | - |
| `mooshroom` | - |
| `magma_cube` | `size` - sets the magma cube size |
| `ocelot` | - |
| `snow_golem` | - |
| `wither` | - |
| `ender_dragon` | - |
| `horse` | `color` - sets the horse color <br> `style` - sets the horse style <br> `saddled` - makes the horse wear a saddle |
| `skeleton_horse` | `saddled` - makes the horse wear a saddle |
| `zombie_horse` | `saddled` - makes the horse wear a saddle |
| `mule` | `chested` - makes the mule wear chests |
| `donkey` | `chested` - makes the mule wear chests |
| `elder_guardian` | - |
| `slime` | `size` - sets the slime size |
| `cod` | - |
| `salmon` | - |
| `pufferfish` | `size` - sets the pufferfish size |
| `tropical_fish` | `type` - sets the fish pattern <br> `color` - sets the fish base color <br> `pattern-color` - sets the pattern color |
| `llama` | `color` - sets the llama color <br> `material` - sets the decor material |
| `polar_bear` | - |
| `armor_stand` | `small` - makes the armor stand small <br> `has-arms` - should the armor stand have arms? <br> `marker` - should it be a marker? (meaning it has a very small collision box) <br> `visible` - should the armor stand be visible? <br> `has-base-plate` - should the armor stand have its base plate? <br> `head-angle` - head angle <br> `body-angle` - body angle <br> `left-arm-angle` - left arm angle <br> `right-arm-angle` - right arm angle <br> `left-leg-angle` - left leg angle <br> `right-leg-angle` - right leg angle |
| `bat` | - |
| `blaze` | - |
| `dolphin` | - |
| `enderman` | `material` - sets the item in its hands |
| `ghast` | - |
| `guardian` | - |
| `illusioner` | - |
| `vindicator` | - |
| `evoker` | - |
| `skeleton` | - |
| `spider` | - |
| `cave_spider` | - |
| `giant` | - |
| `zombie` | `baby` - makes the zombie a baby |
| `zombie_pigman` | - |
| `silverfish` | - |
| `witch` | - |
| `endermite` | - |
| `shulker` | - |
| `cow` | - |
| `chicken` | - |
| `squid` | - |
| `parrot` | `type` - sets the parrot variant |
| `turtle` | - |
| `phantom` | `size` - sets the size of the phantom |
| `drowned` | - |
| `falling_block` | `material` - sets the falling block material |
| `item` | `material` - sets the item material |
| `display` | `view-range` - Sets the view distance/ range of this display. <br> `shadow-radius` - Sets the shadow radius of this display. <br> `shadow-strength` - Sets the shadow strength of this display. <br> `width` - Sets the width of this display. <br> `height` - Sets the height if this display. <br> `billboard` - Sets the [billboard](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/entity/Display.Billboard.html) setting of this entity. The billboard setting controls the automatic rotation of the entity to face the player. <br> `glow-color-override` - Sets the scoreboard team overridden glow color of this display. <br> `brightness` - Sets the brightness override of the entity. <br> &emsp;&emsp;`block` - The block lighting component of this brightness. <br> &emsp;&emsp;`sky` - The sky lighting component of this brightness. <br> `transformation` - Sets the transformation applied to this display. <br> &emsp;&emsp;`interpolation-delay` - Sets the amount of ticks to wait before applying this transformation. If you want to use `interpolation-duration`, then this must be at least 1. <br> &emsp;&emsp;`interpolation-duration` - Sets the amount of ticks over which to animate the transformation. <br> &emsp;&emsp;`loop-interval` - Sets the amount of ticks after which to reapply this transformation. <br> &emsp;&emsp;`translation` - Sets the translation component of this transformation. Default `0,0,0`  <br> &emsp;&emsp;`left-rotation` - Sets the left rotation component of this transformation. Default `0,0,0,1` <br> &emsp;&emsp;`scale` - Sets the scale component of this transformation. Default `1.0,1.0,1.0` <br> &emsp;&emsp;`right-rotation` - Sets the right rotation component of this transformation. Default `0,0,0,1` <br> Multiple transformations can be applied to an entity in sequence by using `transformation-2`, `transformation-3` etc. and setting an `interpolation-delay` on them. <br> |
| `block_display` | `block` - Sets the displayed block. |
| `item_display` | `item` - Sets the displayed item. Supports magic item notation. <br> `item-display-transform` - Sets the [item display transform](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/entity/ItemDisplay.ItemDisplayTransform.html) for this entity. |
| `text_display` | `text` - Sets the displayed text. <br> `line-width` - Sets the maximum line width before wrapping. <br> `background` - Sets the text background color. <br> `text-opacity` - Sets the text opacity. <br> `shadow` - Sets if the text is shadowed. <br> `see-through` - Sets if the text is see through. <br> `default-background` - Sets if the text has its default background. <br> `alignment` - Sets the text [text alignment](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/entity/TextDisplay.TextAlignment.html) for this display. |