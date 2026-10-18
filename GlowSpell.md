[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ext/GlowSpell.java)

```yml
spell-class: ".targeted.ext.GlowSpell"
```

# Description
[ProtocolLib](https://www.spigotmc.org/resources/protocollib.1997/) and [XGlow](https://github.com/Xezard/XGlow) are required for this spell to work.
Targeted spell. Causes the entity to glow, depending on the options below.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `duration` | Duration specified in ticks before the glow expires. Set to 0 to define an infinite duration. | `0` | yes |
| `power-affects-duration` | Whether spell power multiplies `duration`. | `true` | yes |
| `color` | Glow color. Color names can be found [here](https://papermc.io/javadocs/paper/1.16/org/bukkit/ChatColor.html). Empty or invalid values fall back to `white`. | `""` | no |

# Example:

```yaml
Glow:
    spell-class: ".targeted.ext.GlowSpell"
    duration: 0
    color: white  
```
