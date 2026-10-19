# Table Of Contents:
* [General spells](#general-spells)
* [Command spells](#command-spells)
* [Instant spells](#instant-spells)
* [Targeted spells](#targeted-spells)
* [Buff spells](#buff-spells)

Skim the one-liners to pick a type, then open the spell page. Agents: start at [[Agent Guide]].



---
# General Spells:
* [Bow Spell](BowSpell) (`.BowSpell`) — cast sub-spells when a bow/crossbow is shot, hits an entity, or hits a block
* [Dummy Spell](DummySpell) (`.instant.DummySpell` / `.targeted.DummySpell` / `.buff.DummySpell`) — glue: messages, variables, effects-only, or no-op steps in a chain
* [[External Command Spell]] (`.ExternalCommandSpell`) — run player or console commands (bridge to other plugins)
* [Location Spell](LocationSpell) (`.LocationSpell`) — always cast a sub-spell at a fixed configured world location
* [[Menu Spell]] (`.MenuSpell`) — open a GUI whose slots cast other spells
* [Auto Pickup Spell](AutoPickup-Spell) (`.AutoPickupSpell`) — convert picked-up items into variable values
* [Magic Item Menu Spell](MagicItemMenuSpell) (`.MagicItemMenuSpell`) — GUI to browse/select magic items
* [Multi Spell](MultiSpell) (`.MultiSpell`) — cast several helpers in sequence (or pick one at random)
* [Offhand Cooldown Spell](OffhandCooldownSpell) (`.OffhandCooldownSpell`) — put the offhand item on cooldown visually / for cast gating
* [[Passive Spell]] (`.PassiveSpell`) — event entrypoint via `triggers:`; fires listed sub-spells (not cast as a normal sub-spell)
* [Permission Spell](PermissionSpell) (`.PermissionSpell`) — temporarily grant a permission node to the caster
* [Player Menu Spell](PlayerMenuSpell) (`.PlayerMenuSpell`) — GUI of online player heads; cast spells targeting the chosen player
* [Random Spell](RandomSpell) (`.RandomSpell`) — cast one random spell from a weighted list
* [Targeted Multi Spell](TargetedMultiSpell) (`.TargetedMultiSpell`) — Multi that keeps the original entity/location target across helpers
* [Transmogrify Menu Spell](TransmogrifyMenuSpell) (`.TransmogrifyMenuSpell`) — GUI to change `item_model` on the magic item in hand

#### [**Back To Top**](#table-of-contents)



---
# Command Spells:
* [[Admin Teach Spell]] (`.command.AdminTeachSpell`) — admin tool to teach spells to players
* [[Bind Spell]] (`.command.BindSpell`) — bind a spell to a cast item / hotbar slot
* [[Forget Spell]] (`.command.ForgetSpell`) — make a player forget a learned spell
* [[Help Spell]] (`.command.HelpSpell`) — show spell help / usage text to the caster
* [[Imbue Spell]] (`.command.ImbueSpell`) — imbue an item with a spell for casting
* [[Item Serialize Spell]] (`.command.ItemSerializeSpell`) — serialize the held item to YAML under `items/`
* [[Keybind Spell]] (`.command.KeybindSpell`) — bind spells to keybinds
* [[List Spell]] (`.command.ListSpell`) — list spells the player knows / can cast
* [[Reset Spell]] (`.command.ResetSpell`) — reset spells, bindings, and/or variables for players
* [[Scroll Spell]] (`.command.ScrollSpell`) — create or use spell scrolls
* [[Spellbook Spell]] (`.command.SpellbookSpell`) — open/manage a spellbook interface
* [[Sublist Spell]] (`.command.SublistSpell`) — list a filtered subset of spells
* [[Teach Spell]] (`.command.TeachSpell`) — teach a spell to another player
* [[Tome Spell]] (`.command.TomeSpell`) — create or use spell tomes
* [[Unbind Spell]] (`.command.UnbindSpell`) — remove a spell binding from an item/slot

#### [**Back To Top**](#table-of-contents)



---
# [Instant Spells:](Instant-Spell)
## External:
* [Warp Spell](WarpSpell) (`.instant.ext.WarpSpell`) — teleport to a CMI warp (can preserve offset between paired warps)

## Internal:
* [Beam Spell](BeamSpell) (`.instant.BeamSpell`) — instant ray that hits along a line and can cast on hit
* [Block Beam Spell](BlockBeamSpell) (`.instant.BlockBeamSpell`) — beam visualized with temporary blocks; casts along / at end
* [Cast At Mark Spell](CastAtMarkSpell) (`.instant.CastAtMarkSpell`) — cast a sub-spell at the caster's Mark location
* [Confusion Spell](ConfusionSpell) (`.instant.ConfusionSpell`) — make nearby monsters attack each other
* [Conjure Book Spell](ConjureBookSpell) (`.instant.ConjureBookSpell`) — give the caster a configured written book
* [Conjure Firework Spell](ConjureFireworkSpell) (`.instant.ConjureFireworkSpell`) — give or spawn a configured firework
* [Conjure Spell](ConjureSpell) (`.instant.ConjureSpell`) — spawn items into inventory, bag, ender chest, or world drops
* [Craft Spell](CraftSpell) (`.instant.CraftSpell`) — open a crafting table GUI without a workbench block
* [Dowse Spell](DowseSpell) (`.instant.DowseSpell`) — find blocks or entities in a radius (dowsing)
* [Enchant Spell](EnchantSpell) (`.instant.EnchantSpell`) — apply enchantments to the held item
* [Ender Chest Spell](EnderchestSpell) (`.instant.EnderchestSpell`) — open the caster's (or another's) ender chest
* [Flight Path Spell](FlightPathSpell) (`.instant.FlightPathSpell`) — mount an entity and travel along a path to a destination
* [Food Spell](FoodSpell) (`.instant.FoodSpell`) — restore hunger and saturation
* [Forcepush Spell](ForcepushSpell) (`.instant.ForcepushSpell`) — knock nearby entities away from the caster
* [Gate Spell](GateSpell) (`.instant.GateSpell`) — teleport to configured world coordinates (or spawn height)
* [Item Projectile Spell](ItemProjectileSpell) (`.instant.ItemProjectileSpell`) — throw an item as a projectile that can cast on hit
* [Item Tag Spell](ItemTagSpell) (`.instant.ItemTagSpell`) — stamp magic-item PDC tags onto matching legacy stacks
* [Leap Spell](LeapSpell) (`.instant.LeapSpell`) — launch the caster with forward/upward velocity
* [Magnet Spell](MagnetSpell) (`.instant.MagnetSpell`) — pull nearby item drops to the caster
* [Mana Spell](ManaSpell) (`.instant.ManaSpell`) — restore mana
* [Mark Spell](MarkSpell) (`.instant.MarkSpell`) — save the caster's location for Recall / portals / Cast At Mark
* [[Particle Projectile Spell]] (`.instant.ParticleProjectileSpell`) — fire a particle projectile that casts spells on hit
* [Phase Spell](PhaseSpell) (`.instant.PhaseSpell`) — phase through solid blocks in the look direction
* [[Portal Spell]] (`.instant.PortalSpell`) — open a temporary portal to the Mark location others can use
* [[Projectile Spell]] (`.instant.ProjectileSpell`) — shoot a vanilla entity projectile that can cast on hit
* [[Purge Spell]] (`.instant.PurgeSpell`) — kill nearby monsters/animals in a radius
* [[Recall Spell]] (`.instant.RecallSpell`) — teleport the caster to their Mark
* [[Repair Spell]] (`.instant.RepairSpell`) — repair durability on held items / armor
* [[Ritual Spell]] (`.instant.RitualSpell`) — multi-player ritual: several casters must join before it fires
* [[Roar Spell]] (`.instant.RoarSpell`) — force nearby enemies to aggro the caster
* [[Steed Spell]] (`.instant.SteedSpell`) — summon a rideable mount entity
* [[Throw Block Spell]] (`.instant.ThrowBlockSpell`) — throw a falling block that places when it lands
* [Time Spell](TimeSpell) (`.instant.TimeSpell`) — set the world's time
* [Unconjure Spell](UnconjureSpell) (`.instant.UnconjureSpell`) — remove matching items from the caster's inventory
* [Undo Paste Spell](UndoPasteSpell) (`.instant.UndoPasteSpell`) — force early expire of temporary PasteSpell blocks
* [Variable Cast Spell](VariableCastSpell) (`.instant.VariableCastSpell`) — cast the spell whose name is stored in a variable
* [[Velocity Spell]] (`.instant.VelocitySpell`) — set velocity along the look direction
* [[Wall Spell]] (`.instant.WallSpell`) — build a temporary or permanent wall of blocks

#### [**Back To Top**](#table-of-contents)



---
# [Targeted Spells:](Targeted-Spell)

## External:
* [Glow Spell](GlowSpell) (`.targeted.ext.GlowSpell`) — make an entity glow (needs ProtocolLib / XGlow)
* [[Placeholder API Data Spell]] (`.targeted.ext.PlaceholderAPIDataSpell`) — write a PlaceholderAPI placeholder into a player string variable

## Internal:
* [Age Spell](AgeSpell) (`.targeted.AgeSpell`) — set the age of a baby/adult animal
* [Area Effect Spell](AreaEffectSpell) (`.targeted.AreaEffectSpell`) — apply listed spells to entities in a radius
* [[Area Scan Spell]] (`.targeted.AreaScanSpell`) — find matching blocks in a radius and cast spells on them
* [Blink Spell](BlinkSpell) (`.targeted.BlinkSpell`) — teleport the caster to the targeted block
* [Bomb Spell](BombSpell) (`.targeted.BombSpell`) — place a temporary block that casts a spell when it expires
* [[Build Spell]] (`.targeted.BuildSpell`) — place blocks from the caster's inventory at a distance
* [[Capture Spell]] (`.targeted.CaptureSpell`) — capture a mob into a spawn egg
* [Carpet Spell](Targeted-Carpet-Spell) (`.targeted.CarpetSpell`) — place a carpet of blocks at the target (optionally temporary)
* [[Chain Spell]] (`.targeted.ChainSpell`) — bounce a spell from entity to entity
* [Cleanse Spell](CleanseSpell) (`.targeted.CleanseSpell`) — remove fire, potion effects, buffs, stuns, and similar states
* [Clone Spell](CloneSpell) (`.targeted.CloneSpell`) — spawn a fake player clone of the caster
* [[Close Inventory Spell]] (`.targeted.CloseInventorySpell`) — close the target's open inventory/menu
* [Collision Spell](CollisionSpell) (`.targeted.CollisionSpell`) — toggle whether an entity collides with others
* [[Combust Spell]] (`.targeted.CombustSpell`) — set the target on fire
* [Conversation Spell](ConversationSpell) (`.targeted.ConversationSpell`) — chat prompt; store the reply in a variable
* [[Cripple Spell]] (`.targeted.CrippleSpell`) — apply slowness (movement lock) to the target
* [Creature Target Spell](CreatureTargetSpell) (`.targeted.CreatureTargetSpell`) — if caster is a mob, cast a spell on its current AI target
* [Custom Name Visibility Spell](CustomNameVisibilitySpell) (`.targeted.CustomNameVisibilitySpell`) — show/hide an entity's custom name
* [Data Spell](DataSpell) (`.targeted.DataSpell`) — read a data element from the target into a variable
* [[Destroy Spell]] (`.targeted.DestroySpell`) — violently throw/destroy blocks at a location (world-edit style; use carefully)
* [[Disarm Spell]] (`.targeted.DisarmSpell`) — force the target to drop their held item
* [[DoT Spell]] (`.targeted.DotSpell`) — deal damage over time to the target
* [[Drainlife Spell]] (`.targeted.DrainlifeSpell`) — drain health/resources from the target (optionally heal the caster)
* [[Entity Edit Spell]] (`.targeted.EntityEditSpell`) — edit living-entity attributes
* [Entity Select Spell](EntitySelectSpell) (`.targeted.EntitySelectSpell`) — stores the looked-at entity for later retrieval
* [Entity Silence Spell](EntitySilenceSpell) (`.targeted.EntitySilenceSpell`) — mute/unmute mob sounds
* [Entomb Spell](EntombSpell) (`.targeted.EntombSpell`) — trap the target in a block cage
* [Explode Spell](ExplodeSpell) (`.targeted.ExplodeSpell`) — create an explosion at the target location
* [Farm Spell](FarmSpell) (`.targeted.FarmSpell`) — grow crops around the target location
* [Fill Spell](FillSpell) (`.targeted.FillSpell`) — flood-fill a spherical volume with blocks
* [[Fireball Spell]] (`.targeted.FireballSpell`) — launch a fireball projectile
* [[Fly Spell]] (`.targeted.FlySpell`) — set whether the target can fly
* [Forcebomb Spell](Forcebomb-Spell) (`.targeted.ForcebombSpell`) — radial knockback from the target location
* [Force Toss Spell](ForcetossSpell) (`.targeted.ForcetossSpell`) — throw the targeted entity
* [Geyser Spell](GeyserSpell) (`.targeted.GeyserSpell`) — block geyser that launches the target upward
* [Glide Spell](GlideSpell) (`.targeted.GlideSpell`) — set the target's elytra gliding state
* [Grip Spell](GripSpell) (`.targeted.GripSpell`) — teleport the target to the caster
* [Heal Spell](HealSpell) (`.targeted.HealSpell`) — restore health on the target
* [Hold Right Spell](HoldRightSpell) (`.targeted.HoldRightSpell`) — keep casting a spell while right-click is held
* [Homing Missile Spell](HomingMissileSpell) (`.targeted.HomingMissileSpell`) — particle missile that homes on a target
* [Homing Projectile Spell](HomingProjectileSpell) (`.targeted.HomingProjectileSpell`) — entity projectile that homes on a target
* [Levitate Spell](Levitate-Spell) (`.targeted.LevitateSpell`) — levitate the target following look direction (optional pull-in)
* [Lightning Spell](Lightning-Spell) (`.targeted.LightningSpell`) — strike lightning at the target
* [Location Variable Spell](LocationVariableSpell) (`.targeted.LocationVariableSpell`) — save or use a location variable for targeting
* [Loop Spell](LoopSpell) (`.targeted.LoopSpell`) — repeatedly cast spells on a target/location for a duration or iteration count
* [Magic Bond Spell](MagicBondSpell) (`.targeted.MagicBondSpell`) — bond so the target mirrors spells the caster casts
* [[Materialize Spell]] (`.targeted.MaterializeSpell`) — place a block or configured block pattern
* [[Modify Cooldown Spell]] (`.targeted.ModifyCooldownSpell`) — change remaining cooldown on listed spells
* [Mount Spell](MountSpell) (`.targeted.MountSpell`) — mount the caster on (or eject) a target entity
* [Nova Spell](NovaSpell) (`.targeted.NovaSpell`) — expanding ring of blocks/effects that can cast at positions
* [[Offset Location Spell]] (`.targeted.OffsetLocationSpell`) — re-cast targeted spells at an offset from the target
* [Orbit Spell](OrbitSpell) (`.targeted.OrbitSpell`) — orbiting effect around the target that can cast periodically
* [[Pain Spell]] (`.targeted.PainSpell`) — deal instant damage to the target
* [Parse Spell](ParseSpell) (`.targeted.ParseSpell`) — parse/format text into variables (string processing helper)
* [Particle Cloud Spell](ParticleCloudSpell) (`.targeted.ParticleCloudSpell`) — spawn an area effect cloud at the target
* [Paste Spell](PasteSpell) (`.targeted.PasteSpell`) — paste a WorldEdit schematic (often temporary via Altered Block Manager)
* [[Potion Effect Spell]] (`.targeted.PotionEffectSpell`) — apply potion effect(s) to the target
* [Projectile Modify Spell](ProjectileModifySpell) (`.targeted.ProjectileModifySpell`) — modify nearby Particle Projectiles in flight
* [[Pulser Spell]] (`.targeted.PulserSpell`) — place a block that periodically casts spells until removed
* [Regrow Spell](RegrowSpell) (`.targeted.RegrowSpell`) — regrow wool on a sheep
* [Remove Clones Spell](RemoveClonesSpell) (`.targeted.RemoveClonesSpell`) — remove CloneSpell fakes near a location
* [Remove Entity Spell](RemoveEntitySpell) (`.targeted.RemoveEntitySpell`) — remove the targeted entity (supports non-living via can-target)
* [Remove Marks Spell](RemoveMarksSpell) (`.targeted.RemoveMarksSpell`) — clear Mark locations near a point
* [Remove Pulsers Spell](RemovePulsersSpell) (`.targeted.RemovePulsersSpell`) — remove pulsers near a location
* [Replace Spell](ReplaceSpell) (`.targeted.ReplaceSpell`) — replace the targeted block material (optionally temporary)
* [Replace BlockData Spell](ReplaceBlockDataSpell) (`.targeted.ReplaceBlockDataSpell`) — replace block data properties (e.g. open/closed) by string
* [Resource Pack Spell](ResourcePackSpell) (`.targeted.ResourcePackSpell`) — send a resource-pack request to the player
* [Rewind Spell](RewindSpell) (`.targeted.RewindSpell`) — after a delay, rewind the target to an earlier position
* [Riptide Spell](RiptideSpell) (`.targeted.RiptideSpell`) — play the riptide animation/motion on the target
* [Rotate Spell](RotateSpell) (`.targeted.RotateSpell`) — change yaw/pitch or make target/caster face each other
* [Scoreboard Data Spell](ScoreboardDataSpell) (`.targeted.ScoreboardDataSpell`) — copy a scoreboard objective score from the target into a variable
* [Shadowstep Spell](ShadowstepSpell) (`.targeted.ShadowstepSpell`) — teleport the caster to the target entity
* [Shear Spell](ShearSpell) (`.targeted.ShearSpell`) — shear a sheep
* [[Silence Spell]] (`.targeted.SilenceSpell`) — prevent the target from casting spells
* [Skin Spell](SkinSpell) (`.targeted.SkinSpell`) — set a player's skin from texture/signature data
* [Slime Size Spell](SlimeSizeSpell) (`.targeted.SlimeSizeSpell`) — set a slime's size
* [Slot Select Spell](SlotSelectSpell) (`.targeted.SlotSelectSpell`) — force the target's selected hotbar slot
* [Spawn Entity Spell](SpawnEntitySpell) (`.targeted.SpawnEntitySpell`) — spawn a configured entity at the target
* [Spawn Tnt Spell](SpawnTntSpell) (`.targeted.SpawnTntSpell`) — spawn primed TNT at the target
* [Stun Spell](StunSpell) (`.targeted.StunSpell`) — freeze movement and look on the target
* [Summon Spell](SummonSpell) (`.targeted.SummonSpell`) — teleport another player to the caster
* [[Switch Health Spell]] (`.targeted.SwitchHealthSpell`) — swap health values with the target
* [Switch Spell](SwitchSpell) (`.targeted.SwitchSpell`) — swap positions with the target
* [[Tag Entity Spell]] (`.targeted.TagEntitySpell`) — add/remove scoreboard tags on the target
* [Telekinesis Spell](TelekinesisSpell) (`.targeted.TelekinesisSpell`) — activate levers, buttons, and pressure plates at a distance
* [[Teleport Spell]] (`.targeted.TeleportSpell`) — teleport the caster to the looked-at location
* [Totem Spell](TotemSpell) (`.targeted.TotemSpell`) — spawn an armor stand that pulses sub-spells
* [Transmute Spell](TransmuteSpell) (`.targeted.TransmuteSpell`) — change the targeted block to another material
* [Tree Spell](TreeSpell) (`.targeted.TreeSpell`) — grow a tree at the target
* [Undo Spell](UndoSpell) (`.targeted.UndoSpell`) — restore temporary Altered Block Manager changes near a location
* [Update All Clones Spell](UpdateAllClonesSpell) (`.targeted.UpdateAllClonesSpell`) — refresh every CloneSpell fake player globally
* [Update Clone Spell](UpdateCloneSpell) (`.targeted.UpdateCloneSpell`) — refresh CloneSpell fake players in an area
* [Vines Spell](VinesSpell) (`.targeted.VinesSpell`) — grow vines on the targeted block
* [[Volley Spell]] (`.targeted.VolleySpell`) — fire a volley of arrows at the target
* [[Zap Spell]] (`.targeted.ZapSpell`) — instantly break the looked-at block

#### [**Back To Top**](#table-of-contents)



---
# [Buff Spells:](Buff-Spell)

## External:
* [[Disguise Spell]] (`.buff.ext.DisguiseSpell`) — disguise as another entity (requires LibsDisguises)
* [[Voice Effect Spell]] (`.buff.ext.VoiceEffectSpell`) — apply a SneakyConfigurableVoice preset or effect chain while the buff is active

## Internal:
* [[Armor Spell]] (`.buff.ArmorSpell`) — equip temporary summoned armor for the duration
* [Carpet Spell](Buff-Carpet-Spell) (`.buff.CarpetSpell`) — carpet of blocks under the entity that follows movement
* [[Clarity Spell]] (`.buff.ClaritySpell`) — modify reagent cost of spells while active
* [[Damage Empower Spell]] (`.buff.DamageEmpowerSpell`) — multiply damage dealt by spells while active
* [Dodge Spell](DodgeSpell) (`.buff.DodgeSpell`) — chance to dodge incoming Particle Projectiles
* [[Empower Spell]] (`.buff.EmpowerSpell`) — multiply spell power while active
* [Flamewalk Spell](FlamewalkSpell) (`.buff.FlamewalkSpell`) — light nearby entities on fire while walking
* [Frostwalk Spell](Frost-Walk) (`.buff.FrostwalkSpell`) — turn water underfoot into ice (custom frost walker)
* [[Gills Spell]] (`.buff.GillsSpell`) — breathe underwater while active
* [[Haste Spell]] (`.buff.HasteSpell`) — greatly increase sprint speed
* [[Impact Record Spell]] (`.buff.ImpactRecordSpell`) — record internal names of spells that target you into a variable
* [[Invisibility Spell]] (`.buff.InvisibilitySpell`) — hide the player from entities
* [[Invulnerability Spell]] (`.buff.InvulnerabilitySpell`) — ignore configured damage types while active
* [[Lifewalk Spell]] (`.buff.LifewalkSpell`) — grow flowers/plants where you walk
* [[Lightwalk Spell]] (`.buff.LightwalkSpell`) — place temporary light along the player's path
* [[Lilywalk Spell]] (`.buff.LilywalkSpell`) — walk on water via temporary lily pads
* [[Mana Regen Spell]] (`.buff.ManaRegenSpell`) — increase mana regeneration while active
* [[Minion Spell]] (`.buff.MinionSpell`) — summon a minion mob bound to the player
* [[Reach Spell]] (`.buff.ReachSpell`) — extend block place/break reach (instant break)
* [[Reflect Spell]] (`.buff.ReflectSpell`) — reflect incoming spells while active
* [[Resist Spell]] (`.buff.ResistSpell`) — reduce damage from configured sources
* [[See Health Spell]] (`.buff.SeeHealthSpell`) — show the target's health bar
* [See Invisibility Spell](SeeInvisibilitySpell) (`.buff.SeeInvisibilitySpell`) — see through InvisibilitySpell
* [[Spell Haste Spell]] (`.buff.SpellHasteSpell`) — reduce cooldowns / cast times while active
* [[Stealth Spell]] (`.buff.StealthSpell`) — stop aggressive mobs from targeting you
* [Stone Vision Spell](Stonevision-Spell) (`.buff.StonevisionSpell`) — client-side retexture of nearby blocks
* [[Walkway Spell]] (`.buff.WalkwaySpell`) — temporary block path that stays ahead of the entity
* [Water Walk Spell](Waterwalk-Spell) (`.buff.WaterwalkSpell`) — hover/walk above water surfaces
* [Wind Glide Spell](WindGlide-Spell) (`.buff.WindglideSpell`) — elytra-style flight without visible elytra
* [Wind Walk Spell](WindWalkSpell) (`.buff.WindwalkSpell`) — creative-style flight while the buff lasts
