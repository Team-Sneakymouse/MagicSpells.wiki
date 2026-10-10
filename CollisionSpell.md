[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/CollisionSpell.java)

```yml
spell-class: ".targeted.CollisionSpell"
```

# Description:

A targeted spell that sets entity collision.

# Configuration:

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `target-state` | Target state (`on` / `off` / `toggle`). | `toggle` | no |

# Example:

```yaml
collision:
    spell-class: ".targeted.CollisionSpell"
    range: 20
    target-state: toggle
    can-target: nonplayers
```
