Magic Items can be defined in any spell file, but they can also be defined in `general.yml`. This lets you use the same item in multiple places throughout the plugin's configuration without having to define the full [[Cast Items]] format every time.

If you want to define general magic items, the options for it can be found [here](Magic-Items#general-configuration-options). You can define it under the `magic-items` configuration section in `general.yml` or any spell file.
```yml
magic-items:
    <internal name>:
        # This is where the options go.
```

You can give yourself magic items using the `/ms magicitem` command.

### Spigot's ItemStack Serialization Format
If you want to use Spigot's ItemStack serialization then the specification can be found [here](https://www.spigotmc.org/wiki/itemstack-serialization/). You can also generate magic items as ItemStack objects from hand held items using the [[Item Serialize Spell]].

The configuration will go like this:
```yml
magic-items:
    <internal name>:
        type: "external::spigot"
        data:
            # This is where the options go.
```

### Formatting
Certain options support formatting codes, using the format `&<formatting code>`. The formatting codes can be found [here](https://minecraft.gamepedia.com/Formatting_codes). Hex color codes are also supported, by substituting `#RRGGBB` for `<formatting code>`.
Examples: `&c`, `&#66ff00`.

When options specify a format, arguments indicated with angle brackets (`<>`) are required. Optional arguments are indicated with square brackets (`[]`); when specifying an optional argument, all arguments prior to it must be specified.

* **Note:** Magic items (names, lore, book pages) can now make use of the MiniMessage format. Documentation about the MiniMessage format can be found [here](https://docs.adventure.kyori.net/minimessage/)!

### General Configuration Options

| Option | Description | Variable Type | Default |
|---|---|---|---|
| `type` | Material name, as listed [here](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/Material.html). As mentioned above, `type` can also be the string "`external::spigot`" to serialise the item from an ItemStack YAML object defined in `data`. This option is required either way. | String | - |
| `name` | The display name for the item. Supports color codes. You can't parse variables using the `%var` parameters on the item directly, but if this item is an item option on a [[Menu Spell]], they will be parsed. | String | - |
| `amount` | The amount of the item. | Integer | 1 |
| `lore` | A list of strings representing the item's lore. Its capabilities are the same as above. | List | - |
| `enchants` | A list of strings representing enchantments. Format: `<enchantment name> <level>`. | List | - |
| `custom-model-data` | The item's [custom model data](https://minecraft.wiki/w/Data_component_format#custom_model_data) component. Accepts a legacy integer, a string, a string list, or a full component object with `floats`, `strings`, `flags`, and `colors`. | Integer / String / List / Map | - |
| `hide-tooltip` | Defines whether all the item's flags should be hidden. | Boolean | false |
| `invisible-tooltip` | Defines whether the tooltip should be hidden. | Boolean | false |
| `fake-glint` | Applies a fake enchantment glint to the item if it has no enchantments. | Boolean | false |
| `repair-cost` | The item's repair cost. | Integer | 0 |
| `unbreakable` | Whether the item is unbreakable. | Boolean | false |
| `soulbound` | When the item is given to a player (via `/ms magicitem`, [[ConjureSpell]], menus, crafting, etc.), it is bound to that player. Other players cannot pick up or use it. Requires a player receiver at give time. | Boolean | false |
| `expiration` | When the item is given to a player, an expiration timer is started (milliseconds). The item is removed when the timer runs out. An "Expires in …" line is added to lore. | Double | - |
| `attributes` | A list of strings representing [attribute modification](Other-Data-Types#attributes). | List | - |
| `tags` | String list (or comma-separated string) of tag names written onto the item PDC and usable as `#tag` in [[Cast Items]] / cast-item lists. See [Tags](#tags). | List / String | - |
| `ignored-attributes` | As defined [here](Magic-Items#ignored-attributes). Can also be defined when using [Spigot's ItemStack serialization format](Magic-Items#spigots-itemstack-serialization-format). | List | - |
| `blacklisted-attributes` | As defined [here](Magic-Items#blacklisted-attributes). Can also be defined when using [Spigot's ItemStack serialization format](Magic-Items#spigots-itemstack-serialization-format). | List | - |

#### Custom Model Data

`custom-model-data` maps to Minecraft's `minecraft:custom_model_data` component (1.21.4+). Legacy integer values still work and become a single float.

| Form | Example | Result |
|---|---|---|
| Legacy integer | `custom-model-data: 5` | `floats: [5]` |
| String | `custom-model-data: "npc_merchant"` | `strings: ["npc_merchant"]` |
| String list | `custom-model-data: ["npc_merchant", "variant_a"]` | `strings: [...]` |
| Full component | see below | floats / strings / flags / colors |

```yml
magic-items:
    legacy-blade:
        type: diamond_sword
        custom-model-data: 5

    npc-icon:
        type: player_head
        custom-model-data: "npc_merchant"

    styled-item:
        type: stick
        custom-model-data:
            floats: [5.0]
            strings: ["npc_merchant"]
            flags: [true]
            colors: ["#FF00FF"]
```

`colors` entries may be hex strings (`#RRGGBB` / `RRGGBB`) or RGB integers.

#### Soulbound and expiration

`soulbound` and `expiration` are **runtime behaviors**, not visual item properties. They are stored on the magic item definition but only applied when a copy of the item is placed into a player's possession (not on menu icons, entity equipment, or template stacks).

```yml
magic-items:
    timed-token:
        type: paper
        name: "&eEvent Token"
        soulbound: true
        expiration: 3600000  # 1 hour in milliseconds
```

Inline [[Cast Items]] syntax also supports these keys, e.g. `paper{"name":"Token","soulbound":true,"expiration":3600000}`.

When an expired item is removed from a player's inventory, the [[Passive Spell]] `expireitem` trigger fires (optional item filter via TriggerVar).

#### Item Data Components

Magic items support common modern Java [data components](https://minecraft.wiki/w/Data_component_format) as first-class options. These participate in magic-item matching/filters.

| Option | Description | Type |
|---|---|---|
| `item-model` | Custom item model (`minecraft:item_model`). | Namespaced key string |
| `tooltip-style` | Custom tooltip style. | Namespaced key string |
| `rarity` | Item rarity (`common`, `uncommon`, `rare`, `epic`). | String |
| `enchantable` | Enchantability value. | Integer |
| `glider` | Whether the item grants gliding. | Boolean |
| `max-damage` | Maximum durability. | Integer |
| `food` | Food component section (`nutrition`, `saturation`, `can-always-eat`). | Map |
| `use-cooldown` | Use cooldown section (`seconds`, optional `cooldown-group`). `seconds` must be positive; `0` or negative skips the component (item still loads). | Map |
| `equippable` | Equippable section (`slot` required; optional `equip-sound`, `model`, `camera-overlay`, `dispensable`, `swappable`, `damage-on-hurt`). | Map |
| `jukebox-playable` | Song key string, or section with `song` and optional `show-in-tooltip`. | String / Map |
| `components` | Raw Minecraft item-component string (give-argument syntax), applied on top of other options. Useful for components without a first-class key. | String |

```yml
magic-items:
    staff:
        type: stick
        item-model: magic:staff
        rarity: epic
        enchantable: 15
        custom-model-data: "staff_fire"

    snack:
        type: apple
        food:
            nutrition: 4
            saturation: 1.2
            can-always-eat: true
        use-cooldown:
            seconds: 1.5
            cooldown-group: magic:snack

    cape:
        type: paper
        glider: true
        equippable:
            slot: chest
            swappable: true

    disc:
        type: music_disc_cat
        jukebox-playable: minecraft:precipice

    # Escape hatch for any component Paper can parse:
    fancy:
        type: diamond_sword
        components: '[item_model="magic:blade",rarity=epic]'
```

For fully arbitrary stacks (including components not listed above), `type: "external::spigot"` still works.

#### Ignored Attributes
Magic items can sometimes be used as item filters, such as in [modifiers conditions](Magic-Items#modifiers) and [passive triggers](Magic-Items#passive-triggers). They also affect automatic item updates when `enable-update-item-data` is enabled in `general.yml` (see [[General Configuration]]): player join/character load, inventory open, chunk load, and world item spawns (for example chest spills). Player inventory drops (Q / death) are skipped on spawn because those stacks were already updated while in the inventory (`Item.getThrower()` is set). When an [[ItemTagSpell]] is loaded, those same listeners stamp a `magicitem` PDC name **before** rebuilding from the definition, so pre-PDC stacks can be migrated. Options that have been explicitly defined (and in the case of lists, not empty) are used when comparing whether an item matches a magic item. If the item has an attribute that differs from what is defined in an option, the item does not match the magic item. Options listed in `ignored-attributes` are ignored in this comparison.

#### Definition versioning (`magicitem_version`)

Each loaded magic-item definition gets a reproducible fingerprint of its YAML section (or inline string). Created and updated stacks store that value in PDC as `magicspells:magicitem_version` (`LONG`). On auto-update, if `magicspells:magicitem` resolves and the stamped version equals the in-memory definition version, MagicSpells **skips** the full attribute compare/rebuild. Changing the definition’s config body changes the fingerprint, so inventories pick up the new definition on the next update pass. Stacks without a version are compared once, then stamped even when no other attributes change.

**Tradeoff:** while the version matches, MagicSpells will not rebuild stacks whose lore/components were edited outside MagicSpells. Expiration lore refresh remains on its own path. [[ItemTagSpell]] still runs before the version check so unnamed legacy stacks can receive a `magicitem` name first.

If a stack's `magicspells:magicitem` PDC value equals the definition's internal name, filter matching can short-circuit on that name. The automatic item updater uses full attribute comparison when the version is missing or stale, so definition changes still trigger rebuilds for tagged items.

When a tagged magic item is rebuilt by the item updater, ignored attributes are **carried over** from the existing item if present, or **cleared** from the rebuilt item if absent on the source stack. For example, listing `attributes` under `ignored-attributes` lets runtime Bukkit attribute modifiers (such as `mining_speed`) survive config updates without triggering an update by themselves.

For example:
```yml
magic-items:
    broken-sword:
        type: "stone_sword"
        durability: 20
```

Would match any stone sword with 20 durability damage, ignoring any other attribute. However,
```yml
magic-items:
    broken-sword:
        type: "stone_sword"
        durability: 20
        ignored-attributes:
            - DURABILITY
```

Would match any stone sword, regardless of durability damage.

```yml
magic-items:
    miners-pick:
        type: diamond_pickaxe
        name: "&6Miner's Pick"
        attributes:
            - mining_speed 5
        ignored-attributes:
            - attributes
```

The pick keeps whatever attribute modifiers are on the held item across config reloads; changing only `mining_speed` in the config does not force an update. If the item has no attribute modifiers, an update clears them even though the definition lists `attributes`.

##### Stack-level ignored attributes (PDC)

Individual tagged item stacks can store additional ignored attributes in PDC under the key `magicspells:ignored_attributes` (comma-separated attribute names, same names as YAML such as `item-model`, `enchants`, `attributes`).

Effective ignored attributes for a stack are the **union** of:

- `ignored-attributes` on the magic item definition
- attributes listed in the stack's `ignored_attributes` PDC
- legacy: stacks with `transmogrified` PDC also treat `item-model` as ignored

Stack PDC applies everywhere definition `ignored-attributes` apply: magic item matching (modifiers, passive triggers, reagents), and automatic item updates. During an update, the PDC key is preserved on the rebuilt item; ignored attributes are carried over or cleared like definition-level ignored attributes.

The following attributes cannot be set via stack PDC: `amount`, `type`, `magic-item-name`, `persistent-data`.

Spells that modify tagged magic items automatically add stack ignored attributes when appropriate:

- [[TransmogrifyMenuSpell]] — `item-model` on apply; removed on revert
- [[ConjureSpell]] — `enchants` and/or `attributes` when the spell config adds those overlays
- [[EnchantSpell]] — `enchants` when at least one enchant is applied to a tagged magic item

#### Blacklisted Attributes
Similar to `ignored-attributes`, except that any option defined in `blacklisted-attributes` is not allowed to exist on an item when it is compared to a magic item. Blacklisted attributes also apply to automatic item updates: if a tagged item has a blacklisted attribute, it is considered out of date and the updater **removes** that attribute on rebuild (blacklisted takes precedence over ignored).

For example:
```yml
magic-items:
    redstone-cost:
        type: "redstone"
```

Would match any redstone item, regardless of name, lore or enchantments. However,
```yml
magic-items:
    redstone-cost:
        type: "redstone"
        blacklisted-attributes:
            - name
            - lore
            - enchants
```

Would only match redstone items that do **not** have a custom name, lore or enchantments.

#### Tags

`tags` assigns one or more string labels to a magic item. When the item is created, those tags are written to the ItemStack PDC under the MagicSpells namespace key `tags` as a comma-separated string (e.g. `food,weapon`).

Spells can match any item that carries a tag by using `#tagname` in `cast-item(s)`, `left-click-cast-item(s)`, `right-click-cast-item(s)`, or `consume-cast-item(s)` (see [[Spell Configuration#cast-item-options]]). Matching reads the stack PDC first; if absent, it falls back to the loaded magic-item definition named by the stack's `magicitem` PDC entry.

```yml
magic-items:
    apple-of-power:
        type: apple
        name: "&cApple of Power"
        tags: [food, consumable]
```

#### Persistent Data

Persistent data can be added to magic items using the `pdc` and `pdc-permanent` options. These options define custom data stored on the item's Persistent Data Container (PDC). All values are stored as strings.

The data can be defined as a map or as a list of strings in the format `key:value`.

| Option | Description |
|---|---|
| `pdc` | Regular persistent data. These values are added when the item is created. |
| `pdc-permanent` | Permanent persistent data. These values are part of the item's identity and are required for the item to be recognized. |

The difference between `pdc` and `pdc-permanent` is that **permanent** values are essential to the item's identity. If a magic item is updated, permanent values will be corrected to match the configuration. Regular `pdc` values, however, are intended for variable data; they are added to the item upon creation and will be carried over during updates even if they are not defined in the new item's configuration. Their respective namespaced keys are 'magicspells:magicspellsdata_\<key\>' and 'magicspells:magicspellspermanentdata_\<key\>'.

```yml
paladin-runeblade:
    type: music_disc_cat
    custom-model-data: 2
    name: "&6Greater Runeblade"
    pdc-permanent:
        store_value_currency: "gold"
        store_value_amount: "50"
    pdc:
        uses_remaining: "50"
        is_cursed: "false"
```

### Specific Configuration Options

#### Items with Durability
| Option | Description |
|---|---|
| `durability` | The item's durability damage; items with full durability have a damage of 0. |

```yml
magic-items:
    dull-blade:
        type: "stone_sword"
        name: "&8Dull Blade"
        durability: 20
```

#### Potions
| Option | Description | Variable Type |
|---|---|---|
| `potion-effects` | A string list of status effects from. Format: `<potion effect type> (level) [duration] [ambient] [particles] [icon]`. Duration is in ticks (600 by default). A list of potion effect types can be found [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/potion/PotionEffectType.html). | List |
| `potion-color` | Color (hex code) of the potion. | String |
| `potion-data` | Base potion type. Accepts legacy `<type> [extended\|upgraded]` (e.g. `swiftness extended`) and modern names (`long_swiftness`, `strong_healing`). Serialized forms prefer the modern name. See [PotionType](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/potion/PotionType.html). | String |

```yml
magic-items:
    healing-potion:
        type: "splash_potion"
        name: "&#66ff00Healing Potion"
        potion-color: "66ff00"
        potion-effects:
            - "regeneration 1 100 false"
            - "instant_health 1 0"
```

#### Suspicious Stew
| Option | Description | Variable Type |
|---|---|---|
| `potion-effects` | Potion effects of the stew. Format: `<potion effect> [duration]`. Duration is in ticks (600 by default). A list of effects can be found [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/potion/PotionEffectType.html). | List |

```yml
magic-items:
    healing-stew:
        type: "suspicious_stew"
        name: "&aHealing Stew"
        potion-effects:
            - "regeneration 100"
```

#### Firework Stars
| Option | Description | Variable Type | Default |
|---|---|---|---|
| `firework-type` | Type of the firework, as defined [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/FireworkEffect.Type.html). | String | - |
| `trail` | Should the firework have a trail? | Boolean | false |
| `flicker` | Should the firework flicker? | Boolean | false |
| `colors` | Colors (hex codes) of the firework, separated by a comma. | String | - |
| `fade-colors` | Fade colors (hex codes) of the firework, separated by a comma. | String | - |

```yml
magic-items:
    sun-firework-star:
        type: "firework_star"
        name: "&eSun Firework Star"
        trail: true
        flicker: false
        colors: "FFE484, FFCC33, FC9601"
        fade-colors: "B72C3C, D14009"
```

#### Fireworks
| Option | Description | Variable Type | Default |
|---|---|---|---|
| `firework-effects` | Firework effects of the rocket. Format: `<type> <trail> <flicker> <colors> [fade-colors]`. | List | - |
| `power` | Power of the firework rocket (0 - 128). | Integer | 0 |

```yml
magic-items:
    sun-firework:
        type: "firework_rocket"
        name: "&rFirework - &ESun"
        power: 2
        firework-effects:
            - "ball_large true false FFE484,FFCC33,FC9601 B72C3C,D14009"
            - "ball false false B72C3C,D14009"
```

#### Leather Armor
| Option | Description | Variable Type |
|---|---|---|
| `color` | Color (hex code) of the leather armor. | String |

```yml
magic-items:
    bloodied-vest:
        type: "leather_chestplate"
        name: "&#8A0303Bloodied Vest"
        color: "8A0303"
```

#### Skulls
| Option | Description |
|---|---|
| `skull-owner` | The name of the skull's owner. Must be defined if `uuid` is not defined for texture to apply. |
| `uuid` | The UUID of the skull owner. Must be defined if `skull-owner` is not defined for texture to apply. |
| `texture` | The skull's texture. |
| `signature` | The signature for the skull's texture. |

```yml
magic-items:
    jeb-head:
        type: "player_head"
        skull-owner: "jeb_"
        uuid: "853c80ef-3c37-49fd-aa49-938b674adae6"
        texture: "ewogICJ0aW1lc3RhbXAiIDogMTYxMzkzOTQ5NTg2NCwKICAicHJvZmlsZUlkIiA6ICI4NTNjODBlZjNjMzc0OWZkYWE0OTkzOGI2NzRhZGFlNiIsCiAgInByb2ZpbGVOYW1lIiA6ICJqZWJfIiwKICAic2lnbmF0dXJlUmVxdWlyZWQiIDogdHJ1ZSwKICAidGV4dHVyZXMiIDogewogICAgIlNLSU4iIDogewogICAgICAidXJsIiA6ICJodHRwOi8vdGV4dHVyZXMubWluZWNyYWZ0Lm5ldC90ZXh0dXJlLzdmZDliYTQyYTdjODFlZWVhMjJmMTUyNDI3MWFlODVhOGUwNDVjZTBhZjVhNmFlMTZjNjQwNmFlOTE3ZTY4YjUiCiAgICB9LAogICAgIkNBUEUiIDogewogICAgICAidXJsIiA6ICJodHRwOi8vdGV4dHVyZXMubWluZWNyYWZ0Lm5ldC90ZXh0dXJlLzU3ODZmZTk5YmUzNzdkZmI2ODU4ODU5ZjkyNmM0ZGJjOTk1NzUxZTkxY2VlMzczNDY4YzVmYmY0ODY1ZTcxNTEiCiAgICB9CiAgfQp9"
        signature: "XWHSTMXVrh2GWxJx8PX0kedO4t7SS6zpg7aTcslbo4WzKXufuE8DiO61sQm0LbQhMmrP9Zw9jCbkKtYtsruddC+jc5FYbHbpU9+dXLSJ2rWfAHRDbcw6IfrjyAEYPB3IyhoCPGaOitQrGoWIINvdYiipXbPOA3KuOBYdvsLSu30QTtVdujQ/RMCXrA6SIk1YeoVhsztjbWNnzevTe/C2WTSyVFYHNm618HudZbNM2qbDLwOMu0Ddzla+pf9roT3V0jZstStldIptZMOooIUmr57MfIZ6MQ8/76ZSBeaM/KDZu4w3VmyN18sTY+jDWzVm7onw+O3H3FRmJe0oWAofqoA3CoYH52YrkYSsCRo4CDojcX8SXv9DzsudAPnSL3gZ69LKP8VCqRY75TroclFMmptseS57yV9aJCAlFsccstveilefpCSUrVUoM8g/gzhuZwrQCBsVKlzVEQAcwvagxckHj2VqFHBrLoKrJDlG1ZFfHw9qMYvRkEnpHjlvV/CaVchWTeJ4MLt7xuGQM4CbldQELwl6ApwvWNvKLn3uPMJmyrAci3bZHIao9txXbRyn5M2EYMw1ftjDhAqrY982LkDK1WBcFgzTvzhlvBiLHbwLAjGUmdpBYKHfj2c4YPRz8wpnlvhwup81nDta90Lk+a6M1wXpj/V14FxNdWmypww="
```

#### Written Books
| Option | Description | Variable Type |
|---|---|---|
| `title` | Book title. | String |
| `author` | Book author. | String |
| `pages` | A list of strings representing the pages of the book. Line breaks can be represented with `\n`. Supports multi-line strings, a built in feature of YAML, as mentioned [here](https://yaml-multiline.info/)). | List |


```yml
magic-items:
    rule-book:
        type: "written_book"
        title: "&4Rule Book"
        author: "&cAdmin"
        pages:
          - "Read the rules, they are important."
          - "This is page two. It has more rules on it."
          - |
            This is page three.
            It has multiple lines.

            Here's another line.
```

#### Banners
| Option | Description |
|---|---|
| `patterns` | A list of strings representing banner patterns. Format: `<banner pattern> <dye color>`. Click [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/block/banner/PatternType.html) for valid banner patterns, and [here](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/DyeColor.html) for valid dye colors. Shorthand banner pattern identifiers are also supported, as listed [here](https://minecraft.gamepedia.com/Banner/Patterns), under the section "Code". |


```yml
magic-items:
    pillager-banner:
        type: "white_banner"
        patterns:
            - "rhombus_middle cyan"
            - "stripe_bottom light_gray"
            - "stripe_center gray"
            - "stripe_middle black"
            - "half_horizontal light_gray"
            - "circle_middle light_gray"
            - "border black"
    pillager-banner-short:
        type: "white_banner"
        patterns:
            - "mr cyan"
            - "bs light_gray"
            - "cs gray"
            - "ms black"
            - "hh light_gray"
            - "mc light_gray"
            - "bo black"
```

### Uses

In most cases where magic items can be specified, usage of the inline [[Cast Items]] format is also supported. Some major uses of magic items are shown below.

#### Reagent Costs

```yml
magic-items:
    mana-crystal:
        type: "redstone"
        name: "&bMana Crystal"
        lore:
            - "&7Required when casting magic."

heal:
    spell-class: ".targeted.PotionEffectSpell"
    name: "Heal"
    target-self: true
    strength: 1
    duration: 1
    type: "instant_health"
    cost:
        - "mana-crystal 1"
```

#### Modifiers

Certain [modifiers conditions](Modifiers#conditions) take magic items as arguments.

```yml
magic-items:
    essense-stick:
        type: "stick"
        name: "&aEssense Stick"

lift:
    spell-class: ".targeted.PotionEffectSpell"
    name: "Lift"
    modifiers:
        - "holdingprecise essense-stick required"
    target-self: true
    duration: 200
    strength: 1
    type: "jump_boost"
```

#### Passive Triggers

Certain [passive triggers](Passive-Spell#triggers) take magic items as arguments.
```yml
magic-items:
    heavy-sword:
        type: "wooden_sword"
        name: "&#99876b&lHeavy &#99876bSword"

heavy_damage:
    spell-class: ".PassiveSpell"
    triggers:
        - givedamage heavy-sword
    spells:
        - heavy_pain(mode=full)

heavy_pain:
    spell-class: ".targeted.PainSpell"
    damage: 10
    str-cast-target: "&cYou've been heavily damaged!"
```

#### Cast Items

```yml
magic-items:
    booster-wand:
        type: "stick"
        name: "&eBooster &6Wand"
        lore:
            - "&7Grants the user the ability to boost."

boost:
    spell-class: ".targeted.PotionEffectSpell"
    name: "Boost"
    cast-item: "booster-wand"
    target-self: true
    duration: 200
    strength: 1
    type: "speed"
```

```yml
magic-items:
    magic-wand:
        type: "stick"
        name: "&cMagical &6Wand"
        lore:
          - "&7Right click to cast magic."

regen_magic:
    spell-class: ".targeted.PotionEffectSpell"
    right-click-cast-item: "magic-wand"
    target-self: true
    duration: 200
    strength: 1
    type: "regeneration"
```
