[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/FlySpell.java)

```yml
spell-class: ".targeted.FlySpell"
```

# Description
A targeted spell that sets player's flying state.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `set-flying` | If `true`, also sets the player's flying state when enabling flight. If `false`, only changes whether flight is allowed. | `true` | no |
| `target-state` | Target state (on/off/toggle). | `toggle` | no |

# Example:

```yaml
fly:
    spell-class: ".targeted.FlySpell"
    target-state: toggle
    target-self: true
```
