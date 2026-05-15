[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/ShearSpell.java)

```yml
spell-class: ".targeted.ShearSpell"
```

# Description:

Targeted Spell. Shears the targeted sheep.

# Configuration Options:

| Option | Description | Default Value |
|---|---|---|
| `wool-color` | Color of the wool. | "" |
| `min-wool-drop` | Minimal amount of wool to drop. | 1 |
| `max-wool-drop` | Maximum amount of wool to drop | 3 |
| `drop-offset` | Offset of the drop | 1 |
| `force-wool-color` | Should wool's color be forced? | false |
| `random-wool-color` | Should the wool's color be random | false |

# Spell Example:

```yaml
shear: 
    spell-class: ".targeted.ShearSpell"
    cooldown: 15
    wool-color: white
```
