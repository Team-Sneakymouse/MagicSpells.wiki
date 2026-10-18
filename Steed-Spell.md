[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/SteedSpell.java)

```yml
spell-class: ".instant.SteedSpell"
```

# Description
Instant Spell that summons a rideable entity.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `type` | Type of the entity. | horse | no |
| `gravity` | Whether gravity should be applied to the entity. | true | no |
| `has-chest` | Whether mobs with chests should spawn with them. | false | no |
| `jump-strength` | Jump strength for horses. | 1 | yes |
| `color` | Color of the horse (only used when `type` is `horse`). | "" | no |
| `style` | Style of the horse (only used when `type` is `horse`). | "" | no |
| `armor` | Armor of the horse as a [[Magic Items]] string (only used when `type` is `horse`). | "" | no |
| `spell-on-spawn` | [[Sub-spell\|Spell-chaining#sub-spells]] cast when the steed is spawned. | null | no |
| `str-invalid-type` | Message sent when the configured entity type is invalid. | Invalid entity type. | no |
| `str-already-mounted` | Message sent to the caster when they try to use this spell while riding an entity. | You are already mounted! | no |

# Example:

```yaml
steed1:
    spell-class: ".instant.SteedSpell"
    gravity: true
    type: mule
    color: black
    style: none
    has-chest: true
    jump-strength: 0.3
```
