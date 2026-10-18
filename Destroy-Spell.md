[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/DestroySpell.java)

```yml
spell-class: ".targeted.DestroySpell"
```

# Description
Targeted spell. This spell causes major destruction at the target location by throwing blocks into the air. If you are concerned about players destroying your world, do NOT use this spell. This spell does NOT obey plugin restrictions such as WorldGuard. Again, this spell is VERY, VERY DESTRUCTIVE. Use at your own risk.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `vert-radius` | Vertical radius. | `3` | yes |
| `horiz-radius` | Horizontal radius. | `3` | yes |
| `falling-block-max-height` | Max height for falling blocks. | `0` | yes |
| `duration` | Ticks after which the destroy is undone (also subject to UndoDestroySpell). `0` means permanent. | `0` | yes |
| `velocity` | Velocity applied to thrown blocks. | `0` | yes |
| `falling-block-damage` | Damage when a falling block lands on a player. | `0` | yes |
| `throw-chance` | Chance (0–100) that a block is thrown; otherwise it is removed. Use to reduce lag on large destroys. | `100` | yes |
| `check-plugins` | Whether to check other plugins for block break restrictions. | `true` | no |
| `prevent-landing-blocks` | If `true`, blocks disappear rather than land. | `false` | no |
| `resolve-damage-per-block` | Resolve `falling-block-damage` per block instead of once per cast. | `false` | no |
| `resolve-velocity-per-block` | Resolve `velocity` per block instead of once per cast. | `false` | no |
| `resolve-max-height-per-block` | Resolve `falling-block-max-height` per block instead of once per cast. | `false` | no |
| `power-affects-radius` | Whether spell power multiplies the radii. | `false` | yes |
| `affects-containers` | If `false` and no material type lists are set, containers are not affected. | `false` | no |
| `shape` | Destruction volume shape: `cube` or `sphere`. With `sphere`, unequal radii form an ellipsoid. | `cube` | yes |
| `velocity-type` | `up`, `random`, `randomup` / `random_up`, `down`, `toward`, `away`, or `none`. | `none` | no |
| `block-types-to-throw` | [Block materials](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to throw. If omitted, throws all solid blocks except bedrock. | `null` | no |
| `block-types-to-remove` | [Block materials](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to remove completely. If omitted, removes all non-solid blocks. | `null` | no |
| `block-types-to-ignore` | [Block materials](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) to ignore. | `null` | no |

# Example:

```yaml
destroy:
    spell-class: ".targeted.DestroySpell"
    horiz-radius: 3
    vert-radius: 3
    velocity: 1
    velocity-type: randomup
```
