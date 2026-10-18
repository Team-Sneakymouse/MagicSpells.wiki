[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/CaptureSpell.java)

```yml
spell-class: ".targeted.CaptureSpell"
```

# Description
A targeted spell that allows the caster to capture a mob and a Mob Egg is dropped in its place

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `item-name` | Name of the spawned egg item. Use `%name%` for the entity name from `entity-names` in general.yml. | `null` | no |
| `item-lore` | Lore of the spawned egg item. Use `%name%` for the entity name from `entity-names` in general.yml. | `null` | no |
| `gravity` | Whether the dropped egg has gravity. | `true` | no |
| `add-to-inventory` | Whether to add the egg to the caster's inventory rather than dropping it. | `false` | no |
| `power-affects-quantity` | Whether spell power affects the quantity of eggs. | `true` | yes |

# Example:

```yaml
capture:
    spell-class: ".targeted.CaptureSpell"
    range: 100
    item-name: "&6Mob Egg"
    can-target: animals
    add-to-inventory: true
```
