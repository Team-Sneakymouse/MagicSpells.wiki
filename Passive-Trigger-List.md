# Passive Trigger List

Agent skim catalog of every passive trigger registered in `PassiveManager`. For TriggerVar formats, cancellable flags, and entity/location targets, see [[Passive Spell]].

**TriggerVar** is the optional string after the listener name (space-separated), e.g. `ticks 1` or `spellcast tag:combat`. Full TriggerVar / cancellable columns live on [[Passive Spell]].

**Count:** 86 registered triggers (from Java).

## Mismatches

### In Java, missing from [[Passive Spell]] Triggers table

* `consumeitem` — fires when a player consumes (eats/drinks) an item; TriggerVar is Cast Items filter
* `leftclick` — fires on left-click air or block (no item/block TriggerVar)
* `clonekilled` — fires when a false-player Display clone is removed from the world
* `clonemoved` — fires when a false-player Display clone teleports/moves

### On wiki only / not registered

* ~~`equip/unequip`~~ — not a registered name; use separate `equip` and `unequip`

## Triggers

* `anvil` — Fires whenever a player puts an item in a slot of an anvil and attempts to repair it
* `blockbreak` — Fires whenever a player breaks a block
* `blockdamage` — Fires whenever an entity blocks incoming damage with a shield
* `blockplace` — Fires whenever a player places a block
* `buff` — Ensures the buff spells specified in `spells` are always active
* `chat` — Fires whenever a player sends a chat message
* `conjureitem` — Fires whenever an entity conjures an item with a ConjureSpell
* `consumeitem` — fires when a player consumes (eats/drinks) an item; TriggerVar is Cast Items filter
* `craft` — Fires whenever a player crafts an item
* `death` — Fires whenever an entity dies
* `destroyitem` — Fires when a dropped item takes fatal fire/lava damage (dropped by caster)
* `dropitem` — Fires whenever a player drops an item
* `enterbed` — Fires whenever a player enters a bed
* `dismount` — Fires whenever the caster dismounts from an entity
* `enchant` — Fires when a player enchants an item
* `entitytarget` — Fires when an entity targets another entity
* `equip` — Fires when a player equips their own armor
* `expireitem` — Fires when a magic item expires and is purged from the caster's inventory
* `fataldamage` — Fires whenever an entity is dealt fatal damage
* `fish` — Fires whenever a player is fishing
* `foodlevelchange` — Fires whenever a player's food level changes
* `gamemodechange` — Fires whenever a player's game mode changes
* `givedamage` — Fires whenever an entity deals damage to another entity
* `grindstone` — Fires whenever a player puts an item in a grindstone slot
* `hitarrow` — Fires whenever an entity hits an arrow shot on another entity
* `hotbardeselect` — Fires whenever a player deselects an item on their hotbar
* `hotbarselect` — Fires whenever a player selects an item on their hotbar
* `inventoryaction` — Fires whenever a player opens or closes an inventory (excluding opening the player inventory)
* `inventoryclick` — Fires when a player performs an inventory click/action
* `inventoryclose` — Fires whenever a player closes an inventory
* `inventoryopen` — Fires whenever a player opens an inventory (excluding the player's inventory)
* `join` — Fires whenever a player logs in to the server
* `jump` — Fires when an entity jumps (cancel teleports them back)
* `kill` — Fires whenever a player kills an entity
* `leavebed` — Fires whenever a player leaves a bed
* `leftclick` — fires on left-click air or block (no item/block TriggerVar)
* `leftclickblockcoord` — Fires whenever a player left-clicks a block at a specified location
* `leftclickblocktype` — Fires whenever a player left-clicks a block
* `leftclickitem` — Fires whenever a player left-clicks
* `loadcharacter` — Requires SneakyCharacterManager; fires when a player loads a character
* `magicspellsloaded` — Fires whenever the plugin finishes loading
* `manachange` — Fires whenever a player's mana changes
* `missarrow` — Fires whenever an entity misses an arrow shot
* `mount` — Fires whenever the caster mounts an entity
* `mountjump` — Fires whenever a horse jumps
* `offhandswap` — Fires whenever a player swaps their items between their main hand and offhand
* `pickupitem` — Fires whenever a player picks up an item
* `playeranimate` — Fires whenever a player's arm animates due to performing an action
* `playermove` — Fires whenever a player moves
* `playermovetoblock` — Fires whenever a player moves from one block location to another
* `potioneffect` — Fires when an entity's potion effect status changes
* `prepareenchant` — Fires whenever a player puts an item in an enchantment table slot
* `quit` — Fires whenever a player logs off the server
* `regainhealth` — Fires whenever an entity regenerates health
* `resourcepack` — Fires whenever a player's resource pack status changes
* `respawn` — Fires whenever a player respawns
* `rightclickblockcoord` — Fires whenever a player right-clicks a block at a specified location
* `rightclickblocktype` — Fires whenever a player right-clicks a block
* `rightclickentity` — Fires whenever a player right-clicks an entity
* `rightclickitem` — Fires whenever a player right-clicks
* `sheepshear` — Fires whenever a player shears a sheep
* `shoot` — Fires when an entity shoots a bow/crossbow or throws a trident
* `signbook` — Fires whenever a player edits a book
* `smith` — Fires whenever a player puts an item in a smithing table slot
* `spellcasted` — Fires whenever an entity has finished casting a spell
* `spellcast` — Fires whenever an entity has started casting a spell
* `spellselect` — Fires whenever a player has selected a spell on a cast item or bound item
* `spelltargeted` — Fires whenever an entity has been targeted by another entity with a spell
* `spelltarget` — Fires whenever an entity has targeted another entity with a spell
* `startfly` — Fires whenever a player starts flying
* `startglide` — Fires whenever an entity starts gliding
* `startsneak` — Fires whenever a player starts sneaking
* `startsprint` — Fires whenever a player starts sprinting
* `startswim` — Fires whenever an entity starts swimming
* `stopfly` — Fires whenever a player stops flying
* `stopglide` — Fires whenever an entity stops gliding
* `stopsneak` — Fires whenever a player stops sneaking
* `stopsprint` — Fires whenever a player stops sprinting
* `stopswim` — Fires whenever an entity stops swimming
* `takedamage` — Fires whenever an entity takes damage from another entity
* `teleport` — Fires whenever a player teleports
* `ticks` — Fires on a tick interval defined
* `unequip` — Fires when a player unequips their own armor
* `clonekilled` — fires when a false-player Display clone is removed from the world
* `clonemoved` — fires when a false-player Display clone teleports/moves
* `worldchange` — Fires whenever a player teleports to another world
