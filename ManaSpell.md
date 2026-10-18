[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ManaSpell.java)

```yml
spell-class: ".instant.ManaSpell"
```

# Description
Instant spell. A spell that restores mana.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `mana` | How much mana to restore. Negative value takes mana instead. | 25 | yes |
| `power-affects-mana` | Whether spell power multiplies the mana amount. | true | yes |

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
