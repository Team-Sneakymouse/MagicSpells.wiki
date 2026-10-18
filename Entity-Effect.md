[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/EntityEffect.java)

# Description:

This effect only works on the `projectile` effect position. The effect spawns an entity and teleports along the projectile's path.

# Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Type | Default | ConfigData |
|---|---|---|---|---|
| `entity` | A configuration section holding [[Entity Data]]. | Section | null | no |
| `silent` | Defines the entity's silent state. | Boolean | false | no |
| `gravity` | Defines the entity's gravity state. | Boolean | false | no |
| `ai` | Defines the entity's AI state. | Boolean | true | no |
| `riding` | Whether the entity spawns riding the caster. Recommended to use with position caster or buff. | Boolean | false | no |

# Example:

```yaml
effects:
    eff1:
        position: projectile
        effect: entity
        silent: true
        entity:
            entity: pig
```
