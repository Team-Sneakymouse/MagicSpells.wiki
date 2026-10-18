[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/ItemSerializeSpell.java)

```yml
spell-class: ".command.ItemSerializeSpell"
```

# Description
Serializes the item in the caster's main hand to YAML and writes it under `plugins/MagicSpells/items/` as a magic-item-shaped section (MagicSpells does not auto-load those files — move them into a spell file or `general.yml` like other [[Magic Items]]). Uses Spigot ItemStack serialization via the configured serializer key.

**Warning:** this spell is subject to breaking changes.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `serializer-key` | Alternative item reader/serializer key. Leave default unless you know you need another. | external::spigot | no |
| `indentation` | YAML indentation used when writing the file. | 4 | no |

# Example:

```yml
item-serialise:
    spell-class: ".command.ItemSerializeSpell"
    always-granted: true
    incantations: ["/serialise", "/serialize"]
    indentation: 2
    str-cast-self: "Item serialised."
```
