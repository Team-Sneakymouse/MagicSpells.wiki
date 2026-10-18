[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/EntitySilenceSpell.java)

```yml
spell-class: ".targeted.EntitySilenceSpell"
```

# Description
A targeted spell that toggles mob sounds.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `target-state` | Target state (`on` / `off` / `toggle`). | `toggle` | no |

# Example:

```yaml
sound:
    spell-class: ".targeted.EntitySilenceSpell"
    range: 20
    target-state: toggle
    can-target: nonplayers
```
