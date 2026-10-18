[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ZapSpell.java)

```yml
spell-class: ".targeted.ZapSpell"
```

# Description
A targeted spell that instantly breaks the block the caster is looking at.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `allowed-block-types` | A list of allowed [block types](https://jd.papermc.io/paper/1.21/org/bukkit/Material.html) to break. If unset, all blocks are allowed (except disallowed). | null | no |
| `disallowed-block-types` | A list of [block types](https://jd.papermc.io/paper/1.21/org/bukkit/Material.html) not allowed to be broken. | bedrock, lava, water | no |
| `str-cant-zap` | Message when the targeted block is not allowed (or zap is blocked). No solid block in range uses shared `str-no-target` instead. | "" | no |
| `drop-block` | Whether to drop the block or not. | false | no |
| `drop-normal` | Whether to drop the normal type of that block. | true | no |
| `check-plugins` | Check block-related plugins? | true | no |
| `play-break-effect` | Whether to play the block break effect when cast. | true | no |

# Example:

```yaml
zap:
    spell-class: ".targeted.ZapSpell"
    cast-item: stick
    cooldown: 1
    drop-block: false
    drop-normal: true
    check-plugins: true
    range: 15
    str-cant-zap: You can't zap that.
```
