[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/CustomNameVisibilitySpell.java)

```yml
spell-class: ".targeted.CustomNameVisibilitySpell"
```

# Description
A targeted spell that sets entity's custom name visibility.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `target-state` | Target state (`on` / `off` / `toggle`). | `toggle` | no |

# Example:

```yaml
customname:
    spell-class: ".targeted.CustomNameVisibilitySpell"
    range: 20
    target-state: toggle
    can-target: nonplayers
```
