[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/RemoveClonesSpell.java)

```yml
spell-class: ".targeted.RemoveClonesSpell"
```

# Description:

A targeted spell that removes marks near a targeted location.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `radius` | Radius of the spell. | 10 |
| `point-blank` | Should the spell search for marks at the caster's location? | true |
| `clone-spells` | Internal name of the clone spells. If left blanc, it will affect all Clone Spells. | null |

# Example:

```yaml
dwarf-tools-gravedigger-removeclones:
    spell-class: ".targeted.RemoveClonesSpell"
    point-blank: false
    radius: 1.5
```
