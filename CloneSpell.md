[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/CloneSpell.java)

```yml
spell-class: ".targeted.CloneSpell"
```

# Description
Produces a fake player at the targeted location that is a clone of the caster.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `permanent` | If `false`, [[RemoveClonesSpell]] or a plugin reload can remove the clones. | `false` | yes |
| `clone-equipment` | Whether the caster's equipment should be cloned as well. | `true` | yes |
| `point-blank` | If `true`, the clone spawns at the caster's location. | `true` | no |
| `pose` | [Pose](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/entity/Pose.html) name for the clone. | `""` | yes |
| `duration` | Duration in ticks. Only used when `permanent` is `false`. | `0` | no |

# Examples:

```yaml
death-corpse-sleeping:
    spell-class: ".targeted.CloneSpell"
    helper-spell: true
    pose: "sleeping"
    permanent: true
```