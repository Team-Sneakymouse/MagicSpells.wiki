[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/EnderchestSpell.java)

```yml
spell-class: ".instant.EnderchestSpell"
```

# Description
The EnderChest spell is an instant spell that opens the enderchest inventory of the caster.

If the caster has the `magicspells.advanced.<spell-internal-name>` permission, they can specify a player name to open that player's ender chest instead. Example: `/cast enderchest Yu_Tah`

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
This spell has no exclusive configuration options.

# Spell Example

```yaml
Enderchest:
    spell-class: ".instant.EnderchestSpell"
    name: Enderchest
    cast-item: blaze_rod
    description: Opens your ender chest inventory.
    cooldown: 60
```
