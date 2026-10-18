**Description:** Spawns in a spray of items. The items cannot be picked up. They are removed after the defined duration.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/ItemSprayEffect.java)

### Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Type | Default | ConfigData |
|---|---|---|---|---|
| `type` | A material to drop. | String | "" | yes |
| `amount` | Defines the number of items to drop. | Integer | 15 | yes |
| `duration` | Defines the lifetime of the dropped items. | Integer | 10 | yes |
| `force` | Defines the spread of the dropped items. | Double | 1 | yes |
| `fake` | Whether to use NMS packets to spawn fake entities. | Boolean | true | no |
| `custom-model-data` | Custom model data applied to sprayed items. | Integer | null | yes |
| `resolve-force-per-item` | If true, re-resolve `force` for each dropped item. | Boolean | false | no |
| `view-distance` | View distance for fake item packets. | Double | 64 | no |

### Example:
```yaml
effects:
    eff1:
        position: projectile
        effect: itemspray
        type: diamond
        amount: 5
        duration: 100
        force: 1.5
```