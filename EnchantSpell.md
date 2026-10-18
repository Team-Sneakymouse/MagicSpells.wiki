[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/EnchantSpell.java)

```yml
spell-class: ".instant.EnchantSpell"
```

# Description
This spell allows the caster to enchant an item with the provided enchantments.
You can find a list of enchantment names [here.](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/enchantments/Enchantment.html)

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `enchantments` | Which enchantments to use for the spell, and what level they are. Format: `<enchantment> [level]`. Level defaults to `1` if omitted. Enchantment levels support expressions via ConfigData. | null | yes |
| `safe-enchants` | Whether to use safe enchants. | true | no |

# Spell Example:

```yml
Holy_Sword:
    spell-class: ".instant.EnchantSpell"
    enchantments:
        - unbreaking 1
        - knockback 1
        - fire_aspect 1
```

### Notes:

The formatting for the enchantment list is unlike most other spells, which may have you do something like:
```yaml
enchantments:
     - "DAMAGE_ALL 5"
```

It even differs from how enchantments are done on predefined items. Because of this, it may end up confusing even skilled users of the plugin, based on their assumptions of how it should work.
