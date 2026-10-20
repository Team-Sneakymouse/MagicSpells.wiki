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
| [`global`](#global-type) | Shared numeric value for the whole server (no owner) | Double |
| [`player`](#player-type) | Per-player numeric value | Double |
| [`globalstring`](#globalstring-type) | Shared string for the whole server (no owner) | String |
| [`playerstring`](#playerstring-type) | Per-player string | String |
| [`character`](#character-type) | Per-character numeric value (SneakyCharacterManager) | Double |
| [`characterstring`](#characterstring-type) | Per-character string (SneakyCharacterManager) | String |
| [`locationvariable`](#locationvariable-type) | Numeric value keyed by block/region location | Double |
| [`locationstringvariable`](#locationstringvariable-type) | String value keyed by block/region location | String |
| [`distancetolocation`](#distancetolocation-type) | Read-only distance from a player to a fixed location | Double |
| [`squareddistancetolocation`](#squareddistancetolocation-type) | Same as distance, but squared (cheaper comparisons) | Double |

Built-in `meta_*` names (entity/player/server state) are listed under [Meta variables](#meta-variables); they are not declared with `type:`.

### Persistence and lifecycle

Permanent variables are considered for routine saving every **1,200 server ticks** (not necessarily 60 wall-clock seconds at low TPS). Capture is spread across ticks, with at most 256 variable/map entries visited per capture step. One ordered background writer performs file reads for merging, text formatting, atomic replacement and file synchronization. Slow storage does not build an unbounded queue: there is at most one capture or outstanding write; repeated triggers coalesce and changes remain dirty.

- Mutations during capture or writing remain pending unless their exact dirty generation was saved successfully. Failed writes remain dirty and retry on a subsequent save cycle.
- Existing `GLOBAL.txt`, `PLAYER_<id>.txt` / legacy player-name files, character keys and `LOC_<variable>.txt` formats are retained. Player saves preserve unknown keys and character values outside the captured in-memory subset. Existing legacy-name files retain their save-path precedence.
- Player quit requests saving without waiting for storage. Until that save completes, the latest values remain in memory; disconnect is not itself a durability barrier, so a process crash can lose pending changes. A quick rejoin uses dirty in-memory values instead of overwriting them with older disk data.
- Joining waits only for conflicting work for that player, not an unrelated player/global/location save. A name change sharing the same UUID first persists any dirty old-name state. Unrelated joins do not cancel captures. Explicit public save calls and final reload/disable flushes remain **blocking durability barriers**; routine saves and quit requests do not wait for storage.
- Reload checks the final flush before destructive teardown; disable drains the writer before clearing variables. If a final flush fails, MagicSpells reports the failure and refuses to discard unsaved state. There is no flush timeout; hung storage can delay these lifecycle operations. Storage failures or forced process termination cannot guarantee durability.
- Offline player saves use cached/online identity resolution, not blocking offline lookups. Unresolved identities remain dirty and prevent a successful final flush; the error does not expose player names.
- At debug level 2, identity-free persistence messages report capture duration, maximum capture-step duration, in-flight work, write duration, failure count and remaining dirty scope count. No variable values are logged by these messages.

Plugin integrations must mutate/capture variables on the server thread. Persistence writers never traverse live variable maps, regions, players or Bukkit objects. Direct mutations that bypass manager setters require `VariableManager.markDirty(variable, playerName)` afterward. `getDirtyPlayerVariables()` is a read-only snapshot; do not modify it to request persistence.

Player/global string files preserve historical newline flattening: an actual newline becomes literal `n`; literal backslash-plus-`n` text is unchanged. This is not reversible multiline storage.

### General Configuration:

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `type` | Defines the information the variable can contain. Valid types: [`global`](#global-type), [`player`](#player-type), [`globalstring`](#globalstring-type), [`playerstring`](#playerstring-type), [`character`](#character-type), [`characterstring`](#characterstring-type), [`locationvariable`](#locationvariable-type), [`locationstringvariable`](#locationstringvariable-type), [`distancetolocation`](#distancetolocation-type), and [`squareddistancetolocation`](#squareddistancetolocation-type). | String | global |
| `permanent` | Defines if this variable's value should be saved during reloads/restarts. | Boolean | `true` |
| `log-in-coreprotect` | Defines whether changes to this variable are logged as command usage in Coreprotect. | Boolean | `true` |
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
Meta variables are special variables that help you access or modify special data regarding an entity, player, server, or other. An example is getting the server's player count, setting a player's compass target location, etc. A list of these variables can be found [here](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/util/managers/VariableManager.java#L89), but note that they have to start with `meta_` (e.g. `meta_location_x`).

---
### Variable Types:

#### `global` type
* The `global` variable type has no defined owner. If you're modifying it through the `ms variable modify` command, you can specify the `<player>` parameter as `-` or any string which isn't a valid player name.
* The Java variable type of this variable is Double.

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `default` | Defines the default variable value. | Double | `0` |
| `min` | Defines min bounds. | Double | `0` |
| `max` | Defines max bounds. | Double | `Double.MAX_VALUE` |

---
#### `player` type
The `player` variable type is bound to players. All other properties of this variable type are shared with the [`global` variable type](#global-type).

---
#### `globalstring` type
* The `globalstring` variable type is a **global** type too - with no defined owner. When using the `ms variable modify`, use `-` as the `<player>` argument.
* The Java variable type of this variable is String.
* This variable type only has the `default-value` property.

---
#### `playerstring` type
The `playerstring` is player-bound. All other properties are shared with the [`globalstring` variable type](#globalstring-type).

---
#### `character` type
* The `character` variable type is bound to individual characters when using the **SneakyCharacterManager** plugin.
* Each character a player creates will have its own independent value for this variable.
* **Requires:** SneakyCharacterManager plugin must be installed and enabled. If not available, MagicSpells will print an error and refuse to load the variable.
* The Java variable type of this variable is Double.
* All other properties are shared with the [`player` variable type](#player-type).
* **Storage:** Character variables are stored in player files (`PLAYER_<uuid>.txt`) using composite keys: `varName:characterUUID=value`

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

**How it works:**
- Automatically resolves the player's active character using the SneakyCharacterManager API
- When a player switches characters, variable values automatically switch
- Each character maintains completely independent values
- Uses reflection for soft dependency (no hard dependency on SneakyCharacterManager)

---
#### `characterstring` type
* The `characterstring` variable type is bound to individual characters when using the **SneakyCharacterManager** plugin.
* Each character a player creates will have its own independent string value.
* **Requires:** SneakyCharacterManager plugin must be installed and enabled.
* The Java variable type of this variable is String.
* All other properties are shared with the [`character` variable type](#character-type).

**Example configuration:**
```yaml
character_class:
  type: characterstring
  default-value: "Novice"
  permanent: true
```

---
#### `locationvariable` type
* The `locationvariable` type stores numeric values associated with specific block-level regions.
* Regions are typically defined at runtime using a [[Location Variable Spell]].
* The Java variable type is Double.
* All other properties are shared with the [`global` variable type](#global-type).
* **Storage:** Data is saved to `vars/LOC_varname.txt` in `world,x,y,z=value` format.

---
#### `locationstringvariable` type
* The `locationstringvariable` type stores string values associated with specific block-level regions.
* The Java variable type is String.
* All other properties are shared with the [`globalstring` variable type](#globalstring-type).
* **Storage:** Data is saved to `vars/LOC_varname.txt` in `world,x,y,z=value` format.

---
#### `distancetolocation` type
* This variable cannot be modified. It returns distance calculated by the defined configuration.
* The Java variable type of this variable is String.

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `default` | Defines the default value to return if something failed. | Double | `0` |
| `cross-world` | Defines whether the distance can be calculated across worlds. | Boolean | `false` |
| `target-location` | Define location to calculate distance from. Format: `world,x,y,z`. | String | `world,0,0,0` |
| `cross-world-distance-multiplier` | Defines cross-world multiplier. | Double | `1` |

#### `squareddistancetolocation` type
* The `squareddistancetolocation` variable type shares the same properties as the [`distancetolocation` variable type](#distancetolocation-type), but the result is distance squared.
