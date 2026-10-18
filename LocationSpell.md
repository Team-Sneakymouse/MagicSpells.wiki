[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/LocationSpell.java)

```yml
spell-class: ".LocationSpell"
```

# Description
The Location Spell casts another spell at a configured location. Rather than use the caster's position or where they are looking, this spell will **always** cast at the configured location and cannot be redirected.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `location` | The location at which the spell will cast, written as `worldname,x,y,z,yaw,pitch`. | `world,0,0,0` | no |
| `spell` | The [sub-spell](Spell-chaining#sub-spells) to cast at the configured location. |  | no |

# Example:

```yaml
location:
  spell-class: ".LocationSpell"
  location: world,0,0,0
  spell: blink
```
