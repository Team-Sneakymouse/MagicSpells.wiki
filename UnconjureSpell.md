[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/UnconjureSpell.java)

```yml
spell-class: ".instant.UnconjureSpell"
```

# Description
Instant Spell. Removes specified items from the caster's inventory including the hovered item.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `items` | A list of items written using the [[Cast Items]] format that should be unconjured. Quantity can be specified by separating it by a space from the item to make it match against stacks instead. | null | no |

# Example:

```yml
unconjure:
    spell-class: ".instant.UnconjureSpell"
    items:
        - paper 64
```
