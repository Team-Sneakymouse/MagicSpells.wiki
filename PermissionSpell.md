[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/PermissionSpell.java)

```yml
spell-class: ".PermissionSpell"
```

# Description
Temporarily grants the caster the configured permission node.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `duration` | The duration, in ticks, the player will receive the permission for. | 0 | yes |
| `permission-nodes` | A list of permission nodes to grant to the caster. |  | no |

# Example:

```yaml
permission:
  spell-class: ".PermissionSpell"
  duration: 100
  permission-nodes:
    - magicspells.grant.*
```
