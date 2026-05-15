[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/instant/VelocitySpell.java)

```yml
spell-class: ".instant.VelocitySpell"
```

# Description:

Instant spell. A spell that sets your velocity upon the direction you are looking at. Spell power affects this spell.

While not officially a targeted spell, VelocitySpell implements "TargetedEntitySpell" and "TargetedEntityFromLocationSpell", so it can
be casted on entities through the use of other targeted spells.

# Configuration:

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `speed` | The speed of the velocity. | Float | `40` |
| `cancel-damage` | Defines if the velocity change should cause fall damage. | Boolean | `true` |
| `add-velocity-instead` | Whether the velocity should be added instead of set. | Boolean | `false` |

# Example:

```yaml
velocity:
    spell-class: ".instant.VelocitySpell"
    speed: 40
    cancel-damage: false
```
