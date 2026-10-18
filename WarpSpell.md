[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ext/WarpSpell.java)

```yml
spell-class: ".instant.ext.WarpSpell"
```

# Description
Instant spell. Warps the caster to a CMI warp location. This spell is capable of remembering the casters offset to a nearby warp and applying them to the warp location. This means that you can use it to transport between identical copies of the same structure, and have the caster end up on the exact same spot on the target structure as where they started.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `warp-name` | The name of the CMI warp that will be used as the target location. | null | no |
| `warp-name-contains` | If `remember-offset` is used, the name of the reference warp must contain the string in this config. | null | no |
| `remember-offset` | Whether your distance to whichever warp is nearest to you will be remembered after the warp. | true | no |

# Example:

```yaml
airship-warp-1-warp:
    spell-class: ".instant.ext.WarpSpell"
    warp-name-contains: "-airship"
    warp-name: 1-airship
```
