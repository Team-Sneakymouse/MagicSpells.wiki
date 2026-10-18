[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ConfusionSpell.java)

```yml
spell-class: ".instant.ConfusionSpell"
```

# Description
Instant spell. Causes nearby monsters to attack each other.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | The radius of the spell. | 10 | yes |
| `power-affects-radius` | Whether spell power scales the radius. | true | yes |

# Example:

```yaml
confusion:
  spell-class: ".instant.ConfusionSpell"
  description: Cause nearby monsters to attack each other.
  cast-item: stick
  cooldown: 20
  radius: 10
  cost:
      - mana 30
  str-cost: 30 mana
  str-cast-self: You cause nearby monsters to become confused and attack each other.
```
