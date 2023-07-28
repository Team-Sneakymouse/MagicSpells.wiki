[Source Code](https://github.com/MomoPewpew/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/EntityEffect.java)

# Description:

This effect only works on the `projectile` effect position. The effect spawns an entity and teleports along the projectile's path.

# Configuration:

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `entity` | A configuration section holding [[Entity Data]]. | Section | null |
| `silent` | Defines the entity's silent state. | Boolean | false |
| `gravity` | Defines the entity's gravity state. | Boolean | false |
| `ai` | Defines the entity's AI state. | Boolean | true |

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
