# Description:

Cast items are basically [[Magic Items]] defined in a single string line. Due to limitations, not all properties of an item are supported.

**It's best to reference a Magic Item instead**.
```yml
item: magicItemName
```

Spell cast-item lists (`cast-item(s)`, `left-click-cast-item(s)`, `right-click-cast-item(s)`, `consume-cast-item(s)`) also accept `#tag` entries. Those match any magic item that has that tag in config / on the ItemStack PDC (see [[Magic Items#tags]]). Exact magic-item / cast-item matches are tried first, then tags.



## Click-item activation

- `right-click-cast-item(s)` also activates when right-clicking an entity, using the item in the hand reported by the interaction event.
- `left-click-cast-item(s)` also activates on direct player melee hits, using the main-hand item. Projectile and sweep damage are not additional triggers.
- When a matching entity click passes the existing learned-spell, permission and global-cooldown checks and queues a cast, the entity event is cancelled. This prevents the normal entity interaction or melee damage; it does not guarantee that the deferred spell cast succeeds.
- Exact-item and `#tag` matching use the same rules as air/block clicks. A handled melee cast also suppresses the associated bound-spell cast through the existing short suppression window.

For passive `leftclickitem`, `rightclickitem`, and `playeranimate` triggers, a supplied item list remains a restriction even when its entries cannot be resolved. If no entries resolve, the trigger does not activate with any item. Mixed valid/invalid lists match only the valid entries. Omitting the trigger variable, or supplying an empty variable, retains unrestricted behavior.

# Configuration:

The cast-item format is very simple (JSON stringified): `itemType{itemData, itemData,...}`. Here's what can you type in `itemData`:

| Data | Description | Variable Type | Example |
|------|-------------|---------------|---------|
| `name` | Display name of the item. | String | `stone_sword{name:"God Sword"}` |
| `amount` | Amount of the item. | Integer | `stone_sword{amount:2}` |
| `durability` | Durability of the item. | Integer | `stone_sword{durability:10}` |
| `customModelData` / `custom-model-data` | Custom model data of the item. Accepts a legacy integer, a string, a JSON string array, or a JSON object with `floats`, `strings`, `flags`, and `colors`. | Integer / String / Array / Object | `stone_sword{customModelData:20}` / `player_head{custom-model-data:"npc_merchant"}` |
| `color` | Hex color of the item. | String | `leather_boots{color:#214365}` |
| `potion` | Potion type of the item. | String | `potion{potion:mundane}` |
| `title` | Title of the item. | String | `written_book{title:"Interesting Book"}` |
| `author` | Author of the item. | String | `written_book{author:"God"}` |
| `enchants` | Enchants of the item. | `enchantName:enchantLevel` | `stone_sword{enchants:{ fire_aspect:1, smite:2, sharpness:3 }}` |
| `lore` | Lore of the item. | `string1,string2,...` | `stone_sword{lore:["&aVery Strong", "&bStrong", Sword]}` |



# Example:

```yaml
diamond_sword{name:"&aGod Sword", amount:3, enchants:{ fire_aspect:1, smite:2, sharpness:3 }, lore:[Very, Strong, Sword]}
player_head{custom-model-data:"npc_merchant"}
stick{custom-model-data:{floats:[5],strings:["npc_merchant"],flags:[true],colors:["#FF00FF"]}}
```
