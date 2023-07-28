[Source Code](https://github.com/MomoPewpew/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/EntitySilenceSpell.java)

```yml
spell-class: ".targeted.EntitySilenceSpell"
```

# Description:

A targeted spell that toggles mob sounds.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `target-state` | Target state (on/off/toggle). | toggle |

# Example:

```yaml
sound:
    spell-class: ".targeted.EntitySilenceSpell"
    range: 20
    target-state: toggle
    can-target: nonplayers
```
