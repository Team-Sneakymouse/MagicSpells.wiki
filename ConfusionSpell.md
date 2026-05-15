[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/instant/ConfusionSpell.java)

```yml
spell-class: ".instant.ConfusionSpell"
```

# Description:

Instant spell. Causes nearby monsters to attack each other.

# Configuration Options:

| Option | Description | Default Value |
|---|---|---|
| `radius` | The radius of the spell. | 10 |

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
