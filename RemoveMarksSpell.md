[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/RemoveMarksSpell.java)

```yml
spell-class: ".targeted.RemoveMarksSpell"
```

# Description:

A targeted spell that removes marks near a targeted location.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `radius` | Radius of the spell. | 10 |
| `point-blank` | Should the spell search for marks at the caster's location? | false |
| `mark-spell` | Internal name of the mark spell. | "" |

# Example:

```yaml
removemarks:
    spell-class: ".targeted.RemoveMarksSpell"
    radius: 20
    point-blank: true
    mark-spell: "mark"
```
