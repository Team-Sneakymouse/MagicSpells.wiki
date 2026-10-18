[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/SpawnTntSpell.java)

```yml
spell-class: ".targeted.SpawnTntSpell"
```

# Description
A targeted spell that spawns TNT at the target location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `fuse` | Fuse time (in ticks). | 20 | yes |
| `velocity` | Horizontal velocity of the TNT. | 0 | yes |
| `up-velocity` | Upward velocity of the TNT. | same as `velocity` | yes |
| `cancel-gravity` | Should the TNT cancel gravity? | false | no |
| `cancel-explosion` | Should the TNT cancel its explosion? | false | no |
| `prevent-block-damage` | Prevent block damage from the explosion? | false | no |
| `spell` | [Sub-spell](Spell-chaining#sub-spells) to cast at the TNT's explode location. | "" | no |

# Example:

```yaml
tnt:
    spell-class: ".targeted.SpawnTntSpell"
    range: 20
    fuse: 40
    velocity: 0
    prevent-block-damage: true
```
