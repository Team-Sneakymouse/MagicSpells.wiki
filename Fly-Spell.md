[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/FlySpell.java)

```yml
spell-class: ".targeted.FlySpell"
```

# Description:

A targeted spell that sets player's flying state.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `target-state` | Target state (on/off/toggle). | toggle |

# Example:

```yaml
fly:
    spell-class: ".targeted.FlySpell"
    target-state: toggle
    target-self: true
```
