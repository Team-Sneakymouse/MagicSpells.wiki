[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/PassiveSpell.java)

```yml
spell-class: ".PassiveSpell"
```

# Example:

```yml
darkcloak:
    spell-class: ".PassiveSpell"
    triggers:
        - ticks 20
    spells:
        - darkcloak_invis
    modifiers:
        - lightlevel <7 required
```

# Description
Passive spells are different from the rest of the spells in a way that they cannot be cast by the cast command, by cast items (clicking) or as sub-spells (by another spell like the Multi spell). Instead, Passive spells are considered as [main spells](Spell-chaining#main-spells) and they are only cast successfully when the listener listed in `triggers` happens. Only then will the Passive spell process its sub-spells listed in `spells`.

Based on the trigger specified the sub-spells cast are able to target entities that have caused them. For instance, a `takedamage` trigger fires whenever the caster is attacked. Attaching a pain spell with this trigger will hurt the attacker.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `chance` | The likelihood that the passive spell will cast its sub-spells. | `100` | yes |
| `cooldown-per-subject` | A cooldown in seconds that applies to the specific triggering player and subject. This is not yet implemented for every possible trigger type. | `0` | yes |
| `server-cooldown-per-subject` | A cooldown in seconds that applies to the specific subject for the entire server. This is not yet implemented for every possible trigger type. | `0` | yes |
| `charges-per-subject` | The amount of times that a spell can be cast before the cooldown locks you out of it. | `0` | yes |
| `delay` | The amount of time in ticks the passive spell will wait before casting spells. | -1 | yes |
| `can-trigger` | [Target list](Valid-Target-List#mixed) | `players` | no |
| `ignore-cancelled` | If true, the passive will not activate when the triggering event is already cancelled. Ignored when `require-cancelled-event` is true. | `true` | yes |
| `cast-without-target` | If the trigger event contains a targeted entity or location, this controls whether the passive's sub-spells should target them. When true, sub-spells are cast without that target. | `false` | yes |
| `send-failure-messages` | If the casting failed due to the passive's cooldown or reagents (cost) missing, this controls whether the `str-on-cooldown`, `str-missing-reagents` & `str-cost` should be sent. | `false` | yes |
| `cancel-default-action` | Cancel the event that activated this passive spell. For example, cancelling a `takedamage` trigger would negate the damage. | `false` | yes |
| `require-cancelled-event` | If enabled the trigger must be cancelled for the passive spell to cast its sub-spells. | `false` | yes |
| `cancel-default-action-when-cast-fails` | Cancels the event even if the passive spell failed. | `false` | yes |
| `triggers` | A list of triggers that the passive spell will attach itself to. | Empty | no |
| `spells` | A list of [sub-spells](Spell-chaining#sub-spells) to cast. | Empty | no |

## Triggers:

Agents: skim [[Passive Trigger List]] first.

**TriggerVar** references the string after the listener is separated by a space. Some listeners have extra data which can be configured there (e.g. `ticks 1`).
```yml
triggers:
    - ListenerName TriggerVar
    # No trigger var:
    - startsneak
    # With:
    - ticks 1
```

| Listener Name | Description | TriggerVar | Cancellable | Has Entity Target | Has Location Target |
|---------------|-------------|------------|-------------|-------------------|---------------------|
| `anvil` | Fires whenever a player puts an item in a slot of an anvil and attempts to repair it. | `(first) (second) (result)` where arguments can be `any` or an item with the [[Cast Items]] format. | `true` | `false` | `false` |
| `blockbreak` | Fires whenever a player breaks a block. | Comma-separated list of block [materials](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/Material.html). | `true` | `false` | `true` |
| `blockdamage` | Fires whenever an entity blocks incoming damage with a shield | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `true` | `false` |
| `blockplace` | Fires whenever a player places a block. | Comma-separated list of block [materials](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/Material.html). | `true` | `false` | `true` |
| `buff` | Ensures the buff spells specified in `spells` are always active. | | `false` | `false` | `false` |
| `chat` | Fires whenever a player sends a chat message. |  | `false` | `false` | `false` |
| `clonekilled` | Fires when a CloneSpell false-player Display entity is removed from the world. Activates using a nearby living entity as caster (Display entities are not living). | | `false` | `false` | `false` |
| `clonemoved` | Fires when a CloneSpell false-player Display entity teleports/moves. Activates using a nearby living entity as caster; location target is the teleport destination when available. | | `false` | `false` | `true` |
| `conjureitem` | Fires whenever an entity conjures an item with a **ConjureSpell**. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `false` | `false` | `false` |
| `consumeitem` | Fires whenever a player eats or drinks an item (`PlayerItemConsumeEvent`). | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. Empty = any consumed item. | `true` | `false` | `false` |
| `craft` | Fires whenever a player crafts an item. | `item1\|item2\|...` where `item` can be in the [[Cast Items]] format. | `true` | `false` | `false` |
| `death` | Fires whenever an entity dies. | | `false` | `false` | `false` |
| `destroyitem` | Fires whenever a dropped item entity takes fatal damage to fire, fire_tick or lava. The caster is the person who dropped the item. With `cancel-default-action: true`, the damage is cancelled, fire ticks are cleared, and health is restored (item entities often ignore cancel alone). Listeners with `require-cancelled-event` skip the fatal-health check so they still run after that heal. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `true` |
| `dismount` | Fires whenever the caster dismounts from an entity. | | `true` | `false` | `false` |
| `dropitem` | Fires whenever a player drops an item. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `false` |
| `enchant` | Fires whenever a player enchants an item. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `false` |
| `entitytarget` | Fires when an entity targets another entity. | Pipe separated list of [target reasons](https://papermc.io/javadocs/paper/1.18/org/bukkit/event/entity/EntityTargetEvent.TargetReason.html). | `true` | `true` | `false` |
| `enterbed` | Fires whenever a player enters a bed. | | `true` | `false` | `false` |
| `equip` | Fires whenever a player equips armor (`PlayerArmorChangeEvent` with a new piece). | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. Empty = any equip. | `false` | `false` | `false` |
| `expireitem` | Fires whenever a magic item with an expiration timer is removed from the caster's inventory because it expired (scheduled purge, inventory interaction, join/load scan, etc.). Does not fire for expired items on the ground. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `false` | `false` | `false` |
| `fataldamage` | Fires whenever an entity is dealt fatal damage. | `item1\|item2\|...` (where `item` follows the [[Cast Items]] format). Among items you can put [damage causes](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/entity/EntityDamageEvent.DamageCause.html). | `true` | `false` | `false` |
| `fish` | Fires whenever a player is fishing. | Comma separated list of [fishing states](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/player/PlayerFishEvent.State.html) or [entity types](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/entity/EntityType.html). | `true` | `true` | `true` |
| `foodlevelchange` | Fires whenever a player's food level changes. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `true` | `false` |
| `gamemodechange` | Fires whenever a player's game mode changes. | Comma-separated list of [game modes](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/GameMode.html). | `true` | `false` | `false` |
| `givedamage` | Fires whenever an entity deals damage to another entity. | `item1\|item2\|...` (where `item` follows the [[Cast Items]] format). Along with items you can put [damage causes](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/entity/EntityDamageEvent.DamageCause.html) too. | `true` | `true` | `false` |
| `grindstone` | Fires whenever a player puts an item in a grindstone slot. | `(upper) (lower) (result)` where arguments can be `any` or an item using the [[Cast items]] format. | `true` | `false` | `false` |
| `hitarrow` | Fires whenever an entity hits an arrow shot on another entity. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `true` | `false` |
| `hotbardeselect` | Fires whenever a player deselects an item on their hotbar. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `false` |
| `hotbarselect` | Fires whenever a player selects an item on their hotbar. |  `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `false` |
| `inventoryaction` | Fires whenever a player opens or closes an inventory (excluding opening the player inventory). | Comma-separated list of `OPEN` or `CLOSE`. Only the opening action can be cancelled. | `true` | `false` | `false` |
| `inventoryclick` | Fires whenever a player performs an inventory action. | `<inventory action> <magic item> <magic item>` - `<inventory action>` can either be `null` (all inventory actions) or an action as listed [here](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/event/inventory/InventoryAction.html). The first item (defined using the [[Cast Items]] format) filters the item in the clicked inventory slot (if any), and the second filters the item on the player's cursor (if any). Use `null` in either case to match any item. | `true` | `false` | `false` |
| `inventoryclose` | Fires whenever a player closes an inventory. | Comma-separated list of valid inventory names. | `false` | `false` | `false` |
| `inventoryopen` | Fires whenever a player opens an inventory (excluding the player's inventory). | Comma-separated list of valid inventory names. | `true` | `false` | `false` |
| `join` | Fires whenever a player logs in to the server. | | `false` | `false` | `false` |
| `jump` | Fires whenever an entity jumps. Cancelling the jump causes the entity to be teleported back to the location it jumped from. Teleport is not visible to players, but if the event is triggered by a player, it will be visible to the jumping player. | | `true` | `false` | `false` |
| `mountjump` | Fires whenever a horse jumps. The caster will be all the riders of the horse, not the horse itself. | | `true` | `false` | `false` |
| `kill` | Fires whenever a player kills an entity. | Comma-separated list of entity types that can activate this passive trigger (should instead the use option `can-trigger`). | `true` | `true` | `false` |
| `leavebed` | Fires whenever a player leaves a bed. | `true` | `false` | `false` |
| `leftclick` | Fires whenever a player left-clicks air or a block (no item/block filter). Prefer `leftclickitem` / `leftclickblocktype` / `leftclickblockcoord` when you need filters. | | `true` | `false` | `false` |
| `leftclickblockcoord` | Fires whenever a player left-clicks a block at a specified location. | Semicolon-separated list of locations to listen to, with the format  `worldname,x,y,z`. | `true` | `false` | `true` |
| `leftclickblocktype` | Fires whenever a player left-clicks a block. | Comma-separated list of block [materials](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/Material.html). | `true` | `false` | `true` |
| `leftclickitem` | Fires whenever a player left-clicks. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `false` |
| `loadcharacter` | Requires **SneakyCharacterManager**. Fires whenever a player loads a character. | `true` to only trigger when a characters save file is first created or `false` to only trigger when the characters save file already existed. Leave empty to trigger in both cases. | `true` | `false` | `false` |
| `magicspellsloaded` | Fires whenever the plugin finishes loading. | | `false` | `false` | `false` |
| `manachange` | Fires whenever a player's mana changes. | Comma-separated list of [mana change reasons](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/mana/ManaChangeReason.java) | `true` | `false` | `false` |
| `missarrow` | Fires whenever an entity misses an arrow shot. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `false` | `true` | `false` |
| `mount` | Fires whenever the caster mounts an entity. | | `true` | `false` | `false` |
| `offhandswap` | Fires whenever a player swaps their items between their main hand and offhand. | | `true` | `false` | `false` |
| `pickupitem` | Fires whenever a player picks up an item. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `false` |
| `playeranimate` | Fires whenever a player's arm animates due to performing an action. |  `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `false` |
| `playermove` | Fires whenever a player moves. | Tolerance value that dictates how big a movement has to be in order to activate the passive trigger. | `true` | `false` | `false` |
| `playermovetoblock` | Fires whenever a player moves from one block location to another. | | `true` | `false` | `false` |
| `potioneffect` | Fires whenever the state of an entity's potion effect status changes. | `(type) (action) (cause)`. Each option is a comma separated list. `type` is a list of [potion effect types](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/potion/PotionEffectType.html), `action` is a list of [actions](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/event/entity/EntityPotionEffectEvent.Action.html) that caused the change in status of the potion effect and `cause` is the [cause](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/event/entity/EntityPotionEffectEvent.Cause.html) of why the potion effect status changed. Each option can be replaced with a wildcard (`*`), which matches all types/actions/causes. | `true` | `false` | `false` |
| `prepareenchant` | Fires whenever a player puts an item in an enchantment table slot. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `false` |
| `quit` | Fires whenever a player logs off the server. | | `false` | `false` | `false` |
| `regainhealth` | Fires whenever an entity regenerates health. | Comma-separated list of [health regain reasons](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/event/entity/EntityRegainHealthEvent.RegainReason.html) | `true` | `false` | `false` |
| `resourcepack` | Fires whenever a player's resource pack status changes. | Comma-separated list of [resource pack statuses](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/event/player/PlayerResourcePackStatusEvent.Status.html) | `false` | `false` | `false` |
| `respawn` | Fires whenever a player respawns. | | `false` | `false` | `false` |
| `rightclickblockcoord` | Fires whenever a player right-clicks a block at a specified location. | Semi-colon-separated list of locations to listen to, with the format  `worldname,x,y,z`. | `true` | `false` | `true` |
| `rightclickblocktype` | Fires whenever a player right-clicks a block. | Comma-separated list of block [materials](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/Material.html) to listen to. | `true` | `false` | `true` |
| `rightclickentity` | Fires whenever a player right-clicks an entity. | Comma-separated list of [entity types](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/entity/EntityType.html) to listen to. | `true` | `true` | `true` |
| `rightclickitem` | Fires whenever a player right-clicks. | `item1\|item2\|...` where `item` follows the [[Cast Items]] format. | `true` | `false` | `false` |
| `sheepshear` | Fires whenever a player shears a sheep. | Comma-separated list of [dye colors](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/DyeColor.html). | `true` | `true` | `false` |
| `shoot` | Fires whenever an entity shoots a bow/crossbow or throws a trident. Bow/crossbow uses draw force as power; trident throws use power `1`. | | `true` | `false` | `false` |
| `signbook` | Fires whenever a player edits a book. | Comma-separated list of pages. If specified, the trigger will only activate if the book being edited contains a page specified in the **TriggerVar**. | `true` | `false` | `false` |
| `smith` | Fires whenever a player puts an item in a smithing table slot. | `(first) (second) (result)` where arguments can be `any` or an item following the [[Cast items]] format. | `true` | `false` | `false` |
| `spellcast` | Fires whenever an entity has started casting a spell. | String-based [Spell Filter](Spell-Filter#string-based-filter). | `true` | `false` | `false` |
| `spellcasted` | Fires whenever an entity has finished casting a spell. | String-based [Spell Filter](Spell-Filter#string-based-filter). |`false` | `false` | `false` |
| `spellselect` | Fires whenever a player has selected a spell on a cast item or bound item. | String-based [Spell Filter](Spell-Filter#string-based-filter). | `false` | `false` | `false` |
| `spelltarget` | Fires whenever an entity has targeted another entity with a spell. | String-based [Spell Filter](Spell-Filter#string-based-filter). | `true` | `true` | `false` |
| `spelltargeted` | Fires whenever an entity has been targeted by another entity with a spell. | String-based [Spell Filter](Spell-Filter#string-based-filter). | `true` | `true` | `false` |
| `startfly` | Fires whenever a player starts flying. | | `true` | `false` | `false` |
| `startglide` | Fires whenever an entity starts gliding. | | `true` | `false` | `false` |
| `startsneak` | Fires whenever a player starts sneaking. | | `true` | `false` | `false` |
| `startsprint` | Fires whenever a player starts sprinting. | | `true` | `false` | `false` |
| `startswim` | Fires whenever an entity starts swimming. | | `false` | `false` | `false` |
| `stopfly` | Fires whenever a player stops flying. | | `true` | `false` | `false` |
| `stopglide` | Fires whenever an entity stops gliding. | | `true` | `false` | `false` |
| `stopsneak` | Fires whenever a player stops sneaking. | | `true` | `false` | `false` |
| `stopsprint` | Fires whenever a player stops sprinting. | | `true` | `false` | `false` |
| `stopswim` | Fires whenever an entity stops swimming. | | `false` | `false` | `false` |
| `takedamage` | Fires whenever an entity takes damage from another entity. | `item1\|item2\|...` (where `item` follows the [[Cast Items]] format). Among items you can put [damage causes](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/entity/EntityDamageEvent.DamageCause.html). | `true` | `true` | `false` |
| `teleport` | Fires whenever a player teleports. | Comma separated list of [teleport causes](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/event/player/PlayerTeleportEvent.TeleportCause.html). | `true` | `false` | `false` |
| `ticks` | Fires on a tick interval defined. | Server ticks | `false` | `false` | `false` |
| `unequip` | Fires whenever a player unequips armor (`PlayerArmorChangeEvent` when the new piece is empty/air). | `item1\|item2\|...` where `item` follows the [[Cast Items]] format (matches the removed piece). Empty = any unequip. | `false` | `false` | `false` |
| `worldchange` | Fires whenever a player teleports to another world. | Comma-separated list of world names. | `true` | `false` | `false` |

## Event Priority:

An event priority can be appended to your **TriggerVar**. This will let your server know in which order of priority to handle all event listeners (not just PassiveSpells, but events from other sources too). E.g. `dismount_highestpriority`

| Priority | Description |
|----------|-------------|
| `highpriority` | Event call is of high importance. |
| `highestpriority` | Event call is critical and must have the final say in what happens to the event. |
| `lowpriority` | Event call is of low importance. |
| `lowestpriority` | Event call is of very low importance and should be run first, to allow other plugins to customise the outcome further. |
| `monitorpriority` | Event is listened to purely for monitoring the outcome of an event. |
| `normalpriority` | Event call is neither important nor unimportant, and maybe run normally. |

