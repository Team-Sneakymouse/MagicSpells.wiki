[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/instant/FoodSpell.java)

```yml
spell-class: ".instant.FoodSpell"
```

# Description:

Instant spell. Restores Hunger and adds saturation.

# Configuration Options:

| Option | Description | Default Value |
|---|---|---|
| `food` | How much hunger to restore. | 4 |
| `saturation` | How much saturation to add before your hunger decays. | 2.5 |
| `max-saturation` | Max saturation. | 0 |

# Example:

```yaml
Food:
  spell-class: ".instant.FoodSpell"
  cast-item: stick
  cooldown: 10
  food: 4
  saturation: 2.5
```
