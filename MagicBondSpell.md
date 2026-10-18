[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/MagicBondSpell.java)

```yml
spell-class: ".targeted.MagicBondSpell"
```

# Description
Targeted spell, creates a bond between the caster and targeted player which makes the target cast the same spells the caster does.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `duration` | Duration of the spell (in ticks). | `200` | yes |
| `str-duration` | Message sent to the caster and targeted player when the bond is over. | "" | no |

This spell uses [[Spell Filter]] options (`spells`, `denied-spells`, `spell-tags`, `denied-spell-tags`).

# Example:

```yaml
Magic-Bond:
    spell-class: ".targeted.MagicBondSpell"
    duration: 200
    effects:
        eff1:
            position: line
            distance-between: 0.25
            height-offset: 0.5
            effect: particles
            particle-name: end_rod
            horiz-spread: 0.1
            vert-spread: 0.1
            speed: 0.04
            count: 2
```
