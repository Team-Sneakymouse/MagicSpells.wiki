The **Spell Filter** is used to refer to a group of spells.

The reference of spell tags below refers to a general spell option `tags` which can be a list of strings (e.g. `tags: ["Admin"]`).

## Skim

- **Config-based** — YAML map/list under a filter key when the option expects a section (clear allow/deny lists).
- **String-based** — single string when a TriggerVar or compact field needs a filter (e.g. passive `spellcast`).

| Option | One-liner |
|--------|-----------|
| `spells` | Allow only these spell internal names. |
| `denied-spells` | Exclude these spell names. |
| `spell-tags` | Allow only spells with these `tags`. |
| `denied-spell-tags` | Exclude spells with these `tags`. |

Example string filter: `"fireball,!icebolt,tag:combat,!tag:admin"`

## Config-based filter:

| Option | Description |
|--------|-------------|
| `spells` | List of spells the filter will include, ignoring other spells. |
| `denied-spells` | List of spells not included in the filter. |
| `spell-tags` | List of spell tags the filter will include, ignoring other tags. |
| `denied-spell-tags` | List of spell tags not included. |



## String-based filter:

Follows the format: `"allowedSpell,!disallowedSpell,tag:allowedTag,!tag:disallowedTag"`
