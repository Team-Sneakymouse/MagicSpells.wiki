[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/BlinkSpell.java)

```yml
spell-class: ".targeted.BlinkSpell"
```

# Description
Targeted spell. Warps to targeted block

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
Range option controls how far the caster can blink.

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `str-cant-blink` | Message sent if the blink fails. | `You can't blink there.` | no |
| `pass-through-ceiling` | Whether to pass through ceilings. | `false` | no |

# Example:

```yaml
blink:
    spell-class: ".targeted.BlinkSpell"
    range: 20
```
