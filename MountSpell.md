[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/MountSpell.java)

```yml
spell-class: ".targeted.MountSpell"
```

# Description:

A targeted spell that makes you ride your target. 

# Configuration:

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `duration` | Duration of the spell (in ticks). | `0` | yes |
| `reverse` | Should the target ride you instead? | `false` | no |

# Example:

```yaml
Mount:
    spell-class: ".targeted.MountSpell"
    duration: 200
```
