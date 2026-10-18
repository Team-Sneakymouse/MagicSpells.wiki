[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/util/compat/placeholderapi/MagicSpellsPlaceholderExpansion.java)

# Description

Built-in [PlaceholderAPI](https://www.spigotmc.org/resources/placeholderapi.6245/) expansion with identifier `ms`. MagicSpells registers it automatically when PlaceholderAPI is installed.

Ported from [JasperLorelai/Expansion-MagicSpells](https://github.com/JasperLorelai/Expansion-MagicSpells) (GPL-3.0). You do **not** need that separate expansion jar anymore — remove it from `plugins/PlaceholderAPI/expansions/` if present so it does not conflict with the built-in registration.

Use these from other plugins as `%ms_...%`, or inside MagicSpells strings/expressions via `%papi:ms_...%` / `%casterpapi:...%` (see [[Expression]]).

## Notes

- Arguments in `[]` are required; `( )` are optional.
- On failure the placeholder resolves to an empty string. Prefix with `debug_` to get an error message instead (e.g. `%ms_debug_selectedspell%`).
- Spell/variable names may contain leading spaces after bracket-placeholder expansion.
- Optional `,(precision)` scales numeric results to that many decimal places.

## Placeholders

| Placeholder | Description | Requires target |
|-------------|-------------|-----------------|
| `%ms_variable_[varName],(precision)%` | Variable value (string or number). | If the variable is not global. |
| `%ms_variable_max_[varName],(precision)%` | Variable maximum. | No |
| `%ms_variable_min_[varName],(precision)%` | Variable minimum. | No |
| `%ms_offlinevar_...%` | Same shapes as `%ms_variable_...%`, including offline players (permanent player variables). | See description |
| `%ms_cooldown_[spellName],(precision)%` | Configured spell cooldown. | No |
| `%ms_cooldown_now_[spellName],(precision)%` | Remaining cooldown for the target. | Yes |
| `%ms_charges_[spellName]%` | Configured spell charges. | No |
| `%ms_charges_consumed_[spellName]%` | Consumed charges for the target. | Yes |
| `%ms_mana%` | Current mana. | Yes |
| `%ms_mana_max%` | Max mana. | Yes |
| `%ms_buff_[spellName],(precision)%` | Configured buff duration. | No |
| `%ms_buff_now_[spellName],(precision)%` | Remaining buff duration for the target. | Yes |
| `%ms_selectedspell%` | Internal name of the spell bound to the item in the main hand. | Yes |
| `%ms_selectedspell_displayed%` | Display name (`name`) of that spell. | Yes |
| `%ms_data_[dataElement]%` | Value from [[Entity Data]] / `DataLivingEntity` / `DataEntity`. | Depends on element |
| `%ms_item_ms_[magicItemName]%` | Magic item in [[Magic Item String]] form. | No |
| `%ms_item_nbt_[magicItemName]%` | Item in NBT string form. | No |
| `%ms_item_component_[magicItemName]%` | Item in [data component](https://minecraft.wiki/w/Data_component_format) string form. | No |
| `%ms_item_amount_[magicItemName]%` | Item stack amount. | No |

## Example

```yaml
str-cast-self: "%papi:ms_cooldown_now_{ms_selectedspell},0% seconds left"
```
