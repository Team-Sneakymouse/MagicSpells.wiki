[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/VinesSpell.java)

```yml
spell-class: ".targeted.VinesSpell"
```

# Description:

A targeted spell that makes vines grow on the targeted block.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `up` | How far to spread the vines up. | 3 |
| `down` | How far to spread the vines down. | 1 |
| `width` | How far to spread the vines horizontally. | 1 |
| `animate-interval` | Interval between spawning vines. | 0 |

# Example:

```yaml
vines:
    spell-class: ".targeted.VinesSpell"
    up: 3
    down: 3
    width: 0
    animate-interval: 5
```
