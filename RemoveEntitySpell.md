[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/RemoveEntitySpell.java)

```yml
spell-class: ".targeted.RemoveEntitySpell"
```

# Description
Removes the targeted entity from the world. Works with living and non-living entities when `can-target` allows them (see [[Valid Target List]]).

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `allow-players` | If `true`, players may be removed when they match `can-target`. Left `false` so player targets are ignored even if listed. | false | no |

## Example
```yaml
remove_armor_stand:
    spell-class: ".targeted.RemoveEntitySpell"
    can-target: armor_stand,nonliving
    range: 20
```
