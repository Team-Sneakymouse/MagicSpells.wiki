[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/TransmuteSpell.java)

```yml
spell-class: ".targeted.TransmuteSpell"
```

# Description
A targeted spell that sets the targeted block to another material.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `transmutable-types` | List of [blocks](https://jd.papermc.io/paper/1.21/org/bukkit/Material.html) which this spell can target. | null | no |
| `transmute-type` | What [block](https://jd.papermc.io/paper/1.21/org/bukkit/Material.html) should it change to? | gold_block | no |

# Example:

```yaml
transmute:
    spell-class: ".targeted.TransmuteSpell"
    transmutable-types:
        - GRASS_BLOCK
    transmute-type: GOLD_BLOCK
```
