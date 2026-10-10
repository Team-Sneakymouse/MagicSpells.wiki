[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/instant/ManaSpell.java)

```yml
spell-class: ".instant.ManaSpell"
```

# Description:

Instant spell. A spell that restores mana.

# Configuration Options:

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `mana` | How much mana to restore. Negative value takes mana instead. | 25 | yes |
| `power-affects-mana` | Whether spell power multiplies the mana amount. | true | no |

# Example:

```yaml
mana:
  spell-class: ".instant.ManaSpell"
  name: mana
  cooldown: 30
  cast-item: stick
  cost:
    - health 2
  str-cost: "2 health"
  mana: 25
```
