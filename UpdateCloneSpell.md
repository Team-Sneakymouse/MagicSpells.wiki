[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/UpdateCloneSpell.java)

```yml
spell-class: ".targeted.UpdateCloneSpell"
```

# Description:

A targeted spell that updates all fake players that were spawned by the CloneSpell in an area.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `distance-x` | Maximum clone distance across the x-axis. | 1 |
| `distance-y` | Maximum clone distance across the y-axis. | 1 |
| `distance-z` | Maximum clone distance across the z-axis. | 1 |

# Example:

```yaml
updateClones:
    spell-class: ".targeted.UpdateCloneSpell"
    distance-x: 50
    distance-y: 50
    distance-z: 50
```
