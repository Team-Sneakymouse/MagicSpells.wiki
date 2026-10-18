[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/ArmorStandEffect.java)

# Description:
This effect only works on the `projectile` effect position. The effect spawns an armor stand and teleports along the projectile's path.

# Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Type | Default | ConfigData |
|---|---|---|---|---|
| `armorstand` | A configuration section holding [[Entity Data]]. | Section | null | no |
| `gravity` | Defines the armor stand's gravity state. | Boolean | false | no |
| `custom-name` | Defines the armor stand's custom name. | String | "" | no |
| `custom-name-visible` | Defines the armor stand's custom name visibility. | Boolean | false | no |
| `head` | Defines the magic item placed on the armor stand's head. | String | "" | no |
| `mainhand` | Defines the magic item placed on the armor stand's main hand. | String | "" | no |
| `offhand` | Defines the magic item placed on the armor stand's offhand. | String | "" | no |

# Example:

```yaml
effects:
    eff1:
        position: projectile
        effect: armorstand
        armorstand:
            head: pumpkin
            gravity: false
```
