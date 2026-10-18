[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/FoodSpell.java)

```yml
spell-class: ".instant.FoodSpell"
```

# Description
Instant spell. Restores Hunger and adds saturation.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `food` | How much hunger to restore. | 4 | yes |
| `saturation` | How much saturation to add before your hunger decays. | 2.5 | yes |
| `max-saturation` | Max saturation. | 0 | yes |

# Example:

```yaml
Food:
  spell-class: ".instant.FoodSpell"
  cast-item: stick
  cooldown: 10
  food: 4
  saturation: 2.5
```
