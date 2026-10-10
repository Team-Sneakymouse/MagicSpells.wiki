[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/instant/FoodSpell.java)

```yml
spell-class: ".instant.FoodSpell"
```

# Description:

Instant spell. Restores Hunger and adds saturation.

# Configuration Options:

Owned options only; shared base options are on [[Spell Configuration]].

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
