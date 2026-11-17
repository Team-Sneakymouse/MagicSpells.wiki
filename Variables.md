**Description:** In MagicSpells, you can use variables to store information. Variables are defined by their name and the type of information they contain.

Variables can be defined in the `general.yml` file or any spell file. The main configuration looks like this:
```yml
variables:
   varName:
       # (Variable configuration)
```
The variable name (`varName`) should follow a naming convention:
- The name should be meaningful in indicating its use.
- It should not start with numbers or symbols, but a letter.
- It should not contain certain special characters to avoid systems processing the variable name assuming that the special character is some sort of operation. For instance, if the name contains `-`, something might assume that you're trying to do subtraction.
- It should follow `lowerCamelCase`, `UpperCamelCase` or `snake_case` format. (Example: `meta_location_x`)

### Type index

| type | When to use | Java kind |
|---|---|---|
| [`global`](#global-type) | Shared numeric value across the network (no owner) | Double |
| [`player`](#player-type) | Per-player numeric value | Double |
| [`globalstring`](#globalstring-type) | Shared string across the network (no owner) | String |
| [`playerstring`](#playerstring-type) | Per-player string | String |
| [`character`](#character-type) | Per-character numeric value (via SneakyVariables / SneakyCharacterManager) | Double |
| [`characterstring`](#characterstring-type) | Per-character string | String |
| [`location`](#location-type) | Global numeric value keyed by block position | Double |
| [`locationstring`](#locationstring-type) | Global string value keyed by block position | String |
| [`playerlocation`](#playerlocation-type) | Per-player numeric value keyed by block position | Double |
| [`playerlocationstring`](#playerlocationstring-type) | Per-player string value keyed by block position | String |
| [`characterlocation`](#characterlocation-type) | Per-character numeric value keyed by block position | Double |
| [`characterlocationstring`](#characterlocationstring-type) | Per-character string value keyed by block position | String |
| [`distancetolocation`](#distancetolocation-type) | Read-only distance from a player to a fixed location | Double |
| [`squareddistancetolocation`](#squareddistancetolocation-type) | Same as distance, but squared (cheaper comparisons) | Double |

Built-in `meta_*` names (entity/player/server state) are listed under [Meta variables](#meta-variables); they are not declared with `type:`.

### Persistence and lifecycle

Stored variable types are registered with **SneakyVariables** and read/written only through it. MagicSpells no longer reads or writes `plugins/MagicSpells/vars/`.

- `permanent: true` (default) stores values in the shared database; `permanent: false` keeps values in this server's memory only.
- Reloading MagicSpells re-registers definitions (`undefineAll` then `define`) but does **not** flush or clear stored values.
- Offline reads (`/ms variable show` for an offline player, PlaceholderAPI `%ms_offlinevar_...%`) use SneakyVariables' offline API. PAPI fills a small async cache on first miss (returns `""` until filled), refreshes after quit, and drops the cache on join.
- Variable access is main-thread only. Boss bars, exp bars, scoreboard objectives and CoreProtect logging react to `VariableChangeEvent` (CoreProtect only for `ChangeCause.API` on the server where the change happened).
- For **global** number variables, `+` / `-` mods use SneakyVariables' atomic `add`, so concurrent adds from different servers both count. Other operations (`=`, `*`, `/`, …) remain last-write-wins sets.

### General Configuration:

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `type` | Defines the information the variable can contain. See the [type index](#type-index). | String | global |
| `permanent` | When true, values are stored by SneakyVariables (database). When false, values stay in this server's memory only. | Boolean | `true` |
| `log-in-coreprotect` | Defines whether local API changes to this variable are logged as command usage in CoreProtect. | Boolean | `true` |
| `scoreboard-title` | If not defined, this feature will remain being disabled. The scoreboard feature only works for `player` and `character` type variables. Now supports color codes. | String | "" |
| `scoreboard-position` | Defines the position of the scoreboard display. Valid positions: `sidebar`, `nameplate`, or `playerlist`. | String | "" |
| `exp-bar` | Defines whether to display this variable on the experience bar. This does not modify the real experience. The feature only works for `global`, `player`, and `character` variable types. | Boolean | `false` |
| `boss-bar` | If anything is defined here, the variable value will be displayed as the progress of a boss bar. This can be a boss bar title (string), or a [**BossBar**](#bossbar-configuration) configuration section (map). | String or Section | null |

#### BossBar configuration:

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `title` | Defines the title of the boss bar. | String | "" |
| `style` | Defines the [boss bar style](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/boss/BarStyle.html). | String | "solid" |
| `color` | Defines the [boss bar color](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/boss/BarColor.html). | String | "purple" |
| `namespace-key` | Defines the Namespace Key of this boss bar. If this is unique, this boss bar will display separately. | String | "ms_variable" |

---

### Meta variables:
Meta variables are special variables that help you access or modify special data regarding an entity, player, server, or other. An example is getting the server's player count, setting a player's compass target location, etc. A list of these variables can be found [here](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/util/managers/VariableManager.java), but note that they have to start with `meta_` (e.g. `meta_location_x`). They are never stored in SneakyVariables.

---
### Variable Types:

#### `global` type
* The `global` variable type has no defined owner. If you're modifying it through the `ms variable modify` command, you can specify the `<player>` parameter as `-` or any string which isn't a valid player name.
* The Java variable type of this variable is Double.
* Numeric `+` / `-` mods are applied with atomic `add` so concurrent changes across servers both count.

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `default` | Defines the default variable value. | Double | `0` |
| `min` | Defines min bounds (constant or expression). | Double / expression | `0` |
| `max` | Defines max bounds (constant or expression). | Double / expression | `Double.MAX_VALUE` |

---
#### `player` type
The `player` variable type is bound to players. All other properties of this variable type are shared with the [`global` variable type](#global-type).

---
#### `globalstring` type
* The `globalstring` variable type is a **global** type too - with no defined owner. When using the `ms variable modify`, use `-` as the `<player>` argument.
* The Java variable type of this variable is String.
* This variable type only has the `default-value` property. Reset restores `default-value`.

---
#### `playerstring` type
The `playerstring` is player-bound. All other properties are shared with the [`globalstring` variable type](#globalstring-type). When read as a number, the string is parsed; non-numeric strings yield `0`.

---
#### `character` type
* The `character` variable type is bound to the player's active character (resolved by SneakyVariables via SneakyCharacterManager).
* Each character has its own independent value. Without an active character, reads return the default and writes no-op.
* The Java variable type of this variable is Double.
* All other properties are shared with the [`player` variable type](#player-type).

**Example configuration:**
```yaml
character_level:
  type: character
  default: 1
  min: 1
  max: 100
  permanent: true
  boss-bar:
    title: "Level"
    color: GREEN
```

---
#### `characterstring` type
* The `characterstring` variable type is bound to the player's active character.
* The Java variable type of this variable is String.
* All other properties are shared with the [`character` variable type](#character-type) / [`globalstring`](#globalstring-type).

**Example configuration:**
```yaml
character_class:
  type: characterstring
  default-value: "Novice"
  permanent: true
```

---
#### `location` type
* Stores an independent numeric value per block position (global owner). There is no shared region model: each block is its own value.
* Blocks are typically written at runtime with a [[Location Variable Spell]] (sets each selected block).
* The Java variable type is Double.
* All other properties are shared with the [`global` variable type](#global-type).

---
#### `locationstring` type
* Stores an independent string value per block position (global owner).
* The Java variable type is String.
* All other properties are shared with the [`globalstring` variable type](#globalstring-type).

---
#### `playerlocation` type
* Like [`location`](#location-type), but each player has their own per-block values.
* Location mods that need an owner take the caster as the owner.

---
#### `playerlocationstring` type
* Per-player per-block strings. Same owner rules as [`playerlocation`](#playerlocation-type).

---
#### `characterlocation` type
* Like [`location`](#location-type), but each character has their own per-block values.
* Requires an active character for the caster; otherwise writes no-op.

---
#### `characterlocationstring` type
* Per-character per-block strings. Same owner rules as [`characterlocation`](#characterlocation-type).

---
#### `distancetolocation` type
* This variable cannot be modified. It returns distance calculated by the defined configuration.
* The Java variable type of this variable is Double.

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `default` | Defines the default value to return if something failed. | Double | `0` |
| `cross-world` | Defines whether the distance can be calculated across worlds. | Boolean | `false` |
| `target-location` | Define location to calculate distance from. Format: `world,x,y,z`. | String | `world,0,0,0` |
| `cross-world-distance-multiplier` | Defines cross-world multiplier. | Double | `1` |

#### `squareddistancetolocation` type
* The `squareddistancetolocation` variable type shares the same properties as the [`distancetolocation` variable type](#distancetolocation-type), but the result is distance squared.
