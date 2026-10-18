[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/ext/DisguiseSpell.java)

```yml
spell-class: ".buff.ext.DisguiseSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
This spell disguises the entity disguise as another entity.
**LibsDisguises is required for this spell!**

# [Buff Uses:](Buff-Spell#uses)
The buff spell doesn't have **Uses**.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `player-name` | Player name if the disguise entity is a player. | `""` | no |
| `skin-name` | Skin name if the disguise entity is a player. Defaults to `player-name` when unset. | (player-name) | no |
| `burning` | Whether the disguised entity appears to burn. | false | no |
| `glowing` | Whether the disguised entity appears to glow. | false | no |
| `disguise` | Disguise definition. Prefer a LibsDisguises disguise **string** (supports expressions via ConfigData). A legacy [[Entity Data]] config **section** is still accepted but planned for removal. | null | yes |

# Example:

```yaml
Disguise:
    spell-class: ".buff.ext.DisguiseSpell"
    name: "Disguise"
    toggle: true
    disguise:
        entity: tropical_fish
        type: clayfish
        color: red
        pattern-color: blue
```
