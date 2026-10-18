[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/RandomSpell.java)

```yml
spell-class: ".RandomSpell"
```

# Description
Casts a random spell from the specified options.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `pseudo-random` | When enabled, the same option won't be picked in sequence. | true | no |
| `spells` | List of [sub-spells](Spell-chaining#sub-spells) to be picked. Must include probability weight (int) greater than 0 separated by a space. |  | no |
| `check-individual-cooldowns` | Whether each listed spell's cooldown is checked before it can be selected. | true | no |
| `check-individual-modifiers` | Whether each listed spell's modifiers are checked before it can be selected. | true | no |

# Examples:

**Realistic dice with options that can be picked in sequence.**
```yaml
dice:
    spell-class: ".RandomSpell"
    pseudo-random: false
    spells:
      - say1 1
      - say2 1
      - say3 1
      - say4 1
      - say5 1
      - say6 1
```

**Example with pseudo randomness.**
```yaml
notSoRandom:
    spell-class: ".RandomSpell"
    pseudo-random: true
    spells:
      - say1 1
      - say2 1
      - say3 1
```

**Despite weight being 10 on one option, this spell will switch between the two options due to pseudo-random being enabled.**
```yaml
switch:
    spell-class: ".RandomSpell"
    pseudo-random: true
    spells:
      - say1 1
      - say2 10
```
