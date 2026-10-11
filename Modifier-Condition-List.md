# Modifier Condition List

Start here to pick a condition name. Full **ConditionVar** formats, operators, and examples stay on [[Modifiers]].

Registered in core `ConditionManager` (`MagicSpells/…/util/managers/ConditionManager.java`). Details: [[Modifiers#conditions]].

## Action index

Short index of modifier actions (full table on [[Modifiers#actions]]):

* `required` / `require` — fail the spell if the condition fails
* `denied` / `deny` — fail the spell if the condition passes
* `power` / `empower` / `multiply` — multiply spell power by value
* `addpower` / `add` — add value to spell power
* `cooldown` — set spell cooldown (seconds)
* `reagents` — multiply reagent cost by value
* `casttime` — set cast-time (seconds)
* `stop` — stop processing further modifiers if condition passes
* `continue` — stop processing further modifiers if condition fails
* `cast` — cast another spell by internal name
* `castinstead` — cast another spell instead of this one
* `variable` — apply a variable modification
* `string` — set a string variable (`stringVar newValue`)

---

## Conditions by group

### Always / chance / expressions / variables

* `always` — always passes (no random/math overhead)
* `chance` — random pass; ConditionVar is chance out of 100 (supports expressions)
* `collection` — evaluates a named [[Modifier Collections|modifier collection]]
* `data` — compare a data element with operator/value (supports `%castervar` / `%targetvar`)
* `expression` — compare two expressions with an operator
* `expressionstringcontains` — left expression string contains right expression string
* `expressionstringequals` — left expression string equals right expression string
* `variable` — compare a player/location variable with operator/value
* `variablematches` — caster variable equals target (player/location) variable
* `variablestringequals` — string variable equals a given value (`varName:value`)

### Player / entity state

* `absorption` — absorption hearts vs operator/number
* `age` — baby or adult
* `alive` — ticks since last death vs operator/number
* `blocking` — player is blocking with a shield
* `canpickupitems` — entity can pick up items
* `customname` — entity custom name equals ConditionVar (not players; `__` for spaces)
* `customnamevisible` — entity custom name is visible
* `displayname` — display name equals ConditionVar (case-insensitive, color codes)
* `entitytype` — type matches ConditionVar (`player`, `monster`, `animal`, or entity type)
* `falling` — entity is falling
* `flying` — player is flying
* `food` — food level vs operator/number
* `gamemode` — player game mode matches ConditionVar
* `gliding` — entity is gliding
* `health` — health vs operator/number (optional `%`)
* `holdinglead` — entity is leading another entity
* `isnpc` — target is an NPC
* `lastdamagetype` — last damage cause matches ConditionVar
* `lastlife` — previous life alive-time (ticks) vs operator/number
* `level` — XP level vs operator/number
* `name` — username/display name equals ConditionVar
* `namepattern` — name matches regex ConditionVar
* `onfire` — entity is on fire
* `onground` — entity is on the ground
* `onleash` — entity is leashed
* `oxygen` — remaining air vs operator/number
* `permission` — player has permission (wildcard also passes)
* `potioneffect` — has potion effect (`effectType` or `effectType:potency`)
* `riding` — riding entity type in ConditionVar
* `riptiding` — in Riptide animation
* `saturation` — saturation vs operator/number
* `sneaking` — player is sneaking
* `sprinting` — player is sprinting
* `swimming` — player is swimming
* `underwater` — entity is underwater

### World / location / weather / time

* `angle` — angle between locations vs operator/number
* `biome` — in biome(s) (comma-separated, no spaces)
* `day` — time between `0` and `13000`
* `distance` — block distance to target/location vs operator/number
* `elevation` — Y level vs operator/number
* `facing` — facing `south` / `west` / `north` / `east`
* `inblock` — inside block type(s)
* `incuboid` — inside cuboid `world,x1,y1,z1,x2,y2,z2`
* `innomagiczone` — inside named no-magic zone
* `lightlevel` — light level vs operator/number
* `lookingatblock` — looking at block type(s)
* `moonphase` — moon phase matches ConditionVar
* `night` — time between `13000` and `23000`
* `onblock` — standing on block type(s)
* `outside` — no blocks above (sky access)
* `overblock` — block type within height below (`block;height`; negative height checks above)
* `overground` — solid/collidable ground within ConditionVar depth blocks below
* `pitch` — pitch vs operator/number
* `playercount` — online player count vs operator/number
* `playeronline` — an online player username matches ConditionVar
* `raining` — raining at entity/target location
* `receivingredstone` — redstone power at location vs operator/number
* `roof` — non-air block above within height (default 10)
* `rotation` — yaw (allows negative) vs operator/number
* `signtext` — sign text at `world,x,y,z,…` matches
* `storm` — storm weather at location
* `testforblock` — block at `world,x,y,z=block` matches
* `thundering` — thunder weather at location
* `time` — world time in `startTime-endTime` range
* `underblock` — under block type within height (`block;height`)
* `uptime` — server uptime seconds greater than ConditionVar
* `world` — in named world
* `yaw` — yaw vs operator/number

### Items / inventory / equipment

* `chestcontains` — chest at location contains magic item (`world,x,y,z,item`)
* `durability` — durability of slot(s) vs operator/number
* `hasitem` — inventory has item (`material:durability|customName`)
* `hasitemamount` — item count vs operator (`[op]number;magicItem`)
* `hasitempdc` — slotted item has a magic-item PDC key (`slot;key`)
* `hasitemprecise` — inventory has [[Cast Items]] item
* `holding` — main hand matches item format list
* `itempdccontains` — slotted PDC string contains value (`slot;key;right`)
* `itempdcequals` — slotted PDC string equals value (`slot;key;right`)
* `itempdcexpression` — slotted PDC numeric compare (`slot;key[op]right`)
* `holdingprecise` — main hand matches [[Cast Items]]
* `hotbarprecise` — hotbar (0–8) or offhand has [[Cast Items]]
* `hoveringwith` — cursor item in open inventory matches [[Cast Items]]
* `offhand` — offhand matches item format list
* `offhandprecise` — offhand matches [[Cast Items]]
* `openslots` — empty inventory slots vs operator/number
* `slotselected` — selected hotbar slot vs operator/number
* `wearing` — any armor slot matches item format list
* `wearinginslot` — specific armor slot matches (`slot=itemType`)
* `wearingprecise` — any armor slot matches [[Cast Items]]

### Spells / casting / buffs / power

* `advancement` — has advancement (use `minecraft:` namespace)
* `beneficial` — this spell is marked beneficial
* `buffactive` — named buff spell is active on entity
* `casting` — currently casting (optional specific spell)
* `hasmark` — has mark from named mark spell
* `hasspell` — player knows spell by internal name
* `hastarget` — entity has a target
* `leaping` — airborne from named leap spell velocity
* `locationmatchesschematic` — location matches schematic in `plugins/MagicSpells/schematics`
* `loopactive` — named loop spell is active on target
* `mana` — mana vs operator/number (optional `%`)
* `maxmana` — max mana vs operator/number (optional `%`)
* `oncooldown` — named spell is on cooldown
* `ownedbuffactive` — buff from this modifier’s caster is active
* `ownedloopactive` — loop from this modifier’s caster is active
* `power` — spell power vs operator/number
* `spellcaststate` — current cast state matches ConditionVar
* `spellselected` — bound/selected spell passes string [[Spell Filter]]
* `spelltag` — this spell’s tag matches ConditionVar
* `targeting` — target entity type matches ConditionVar list
* `targetmaxhealth` — target max health vs operator/number
* `velocityactive` — named VelocitySpell currently jumping the entity

### Teams / money / XP / scoreboard

* `hasscoreboardtag` — has scoreboard tag (supports variables)
* `magicxpabove` — Magic XP for school(s) at/above amount (`school:amount` list)
* `magicxpbelow` — Magic XP for school(s) at/below amount (`school:amount` list)
* `money` — economy balance vs operator/number
* `onsameteam` — same scoreboard team as targeted player
* `onteam` — on named scoreboard team
* `richerthan` — richer than targeted player

### Line of sight / targeting helpers

* `los` — caster has line of sight to target entity or location

### Integrations

* `charactertag` — SneakyCharacterManager: current character has tag
* `griefpreventionisowner` — player owns the GriefPrevention claim they are in
* `inregion` — inside WorldGuard region (`world:regionName`)
* `pluginenabled` — named plugin is enabled
* `worldguardbooleanflag` — top region boolean flag is TRUE
* `worldguardmembership` — region membership: `owner`, `member`, or `member_only`
* `worldguardstateflag` — top region state flag is ALLOW

---

## Alphabetical (names only)

`absorption`, `advancement`, `age`, `alive`, `always`, `angle`, `beneficial`, `biome`, `blocking`, `buffactive`, `canpickupitems`, `casting`, `chance`, `charactertag`, `chestcontains`, `collection`, `customname`, `customnamevisible`, `data`, `day`, `displayname`, `distance`, `durability`, `elevation`, `entitytype`, `expression`, `expressionstringcontains`, `expressionstringequals`, `facing`, `falling`, `flying`, `food`, `gamemode`, `gliding`, `griefpreventionisowner`, `hasitem`, `hasitemamount`, `hasitempdc`, `hasitemprecise`, `hasmark`, `hasscoreboardtag`, `hasspell`, `hastarget`, `health`, `holding`, `holdinglead`, `holdingprecise`, `hotbarprecise`, `hoveringwith`, `inblock`, `incuboid`, `innomagiczone`, `inregion`, `isnpc`, `itempdccontains`, `itempdcequals`, `itempdcexpression`, `lastdamagetype`, `lastlife`, `leaping`, `level`, `lightlevel`, `locationmatchesschematic`, `lookingatblock`, `loopactive`, `los`, `magicxpabove`, `magicxpbelow`, `mana`, `maxmana`, `money`, `moonphase`, `name`, `namepattern`, `night`, `offhand`, `offhandprecise`, `onblock`, `oncooldown`, `onfire`, `onground`, `onleash`, `onsameteam`, `onteam`, `openslots`, `outside`, `overblock`, `overground`, `ownedbuffactive`, `ownedloopactive`, `oxygen`, `permission`, `pitch`, `playercount`, `playeronline`, `pluginenabled`, `potioneffect`, `power`, `raining`, `receivingredstone`, `richerthan`, `riding`, `riptiding`, `roof`, `rotation`, `saturation`, `signtext`, `slotselected`, `sneaking`, `spellcaststate`, `spellselected`, `spelltag`, `sprinting`, `storm`, `swimming`, `targeting`, `targetmaxhealth`, `testforblock`, `thundering`, `time`, `underblock`, `underwater`, `uptime`, `variable`, `variablematches`, `variablestringequals`, `velocityactive`, `wearing`, `wearinginslot`, `wearingprecise`, `world`, `worldguardbooleanflag`, `worldguardmembership`, `worldguardstateflag`, `yaw`
