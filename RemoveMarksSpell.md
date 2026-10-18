[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/RemoveMarksSpell.java)

```yml
spell-class: ".targeted.RemoveMarksSpell"
```

# Description
A targeted spell that removes marks near a targeted location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | Radius of the spell. | 10 | yes |
| `point-blank` | Should the spell search for marks at the caster's location? | false | no |
| `power-affects-radius` | Should the radius be affected by the spell's power? | true | yes |
| `mark-spell` | Internal name of the mark spell. | "" | no |

# Example:

```yaml
removemarks:
    spell-class: ".targeted.RemoveMarksSpell"
    radius: 20
    point-blank: true
    mark-spell: "mark"
```
