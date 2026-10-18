[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/GlideSpell.java)

```yml
spell-class: ".targeted.GlideSpell"
```

# Description
A targeted spell that sets entity's gliding state.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `target-state` | Target state (on/off/toggle). | `toggle` | no |

# Example:

```yaml
glide:
    spell-class: ".targeted.GlideSpell"
    range: 20
    target-state: toggle
    can-target: nonplayers
```
