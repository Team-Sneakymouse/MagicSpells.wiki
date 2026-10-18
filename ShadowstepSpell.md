[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ShadowstepSpell.java)

```yml
spell-class: ".targeted.ShadowstepSpell"
```

# Description
Targeted Spell. Teleports the caster to the target.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `yaw` | Modifies yaw of the location by the set value. | 0 | yes |
| `pitch` | Modifies pitch of the location by the set value. | 0 | yes |
| `distance` | Distance from the target (overrides `relative-offset` when not `-1`). | -1 | yes |
| `relative-offset` | Relative offset applied at the target's location. | -1,0,0 | no |
| `str-no-landing-spot` | Message sent to the caster when there isn't a safe spot to teleport. | "Cannot shadowstep there." | no |

# Example:

```yaml
Shadowstep:
    spell-class: ".targeted.ShadowstepSpell"
    name: Shadowstep
    cast-item: stick
    cooldown: 15
    relative-offset: -1,0,0
    can-target: players,nonplayers
```
