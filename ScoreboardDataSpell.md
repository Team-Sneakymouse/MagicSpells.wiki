[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ScoreboardDataSpell.java)

```yml
spell-class: ".targeted.ScoreboardDataSpell"
```

# Description
Reads the target's score from a main-scoreboard objective and writes it into a MagicSpells variable (string variables get the score as text; numeric variables get the numeric score).

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `variable-name` | Variable that receives the objective score. | "" | no |
| `objective-name` | Name of the Bukkit scoreboard objective on the main scoreboard. | "" | no |

# Example:

```yml
variables:
  score_out:
    type: playerstring
    permanent: false

readscore:
    spell-class: ".targeted.ScoreboardDataSpell"
    target-self: true
    variable-name: score_out
    objective-name: kills
```
