[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/instant/PortalSpell.java)

```yml
spell-class: ".instant.PortalSpell"
```

# Description:

Instant Spell that opens a portal to your marked location for a short time, which can be used multiple times by other players.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `mark-spell` | Internal name of the mark spell. | "" |
| `second-mark-spell` | Internal name of the second mark spell, if it's empty, it's going to use the caster's current location | "" |
| `teleport-cost` | Cost of each teleportation, [reagent list](Other-Data-Types#reagents). | empty |
| `duration` | Duration of the portal (in ticks). | 400 |
| `min-distance` | Minimum distance between the marks. | 10 |
| `max-distance` | Maximum distance between the marks. | 0 |
| `effect-interval` | Interval between playing effects at the portal's location (in ticks). | 10 |
| `teleport-cooldown` | Cooldown before each teleportation (in seconds). | 5 |
| `vert-radius` | Vertical radius of the portal. | 1 |
| `horiz-radius` | Horizontal radius of the portal. | 1 |
| `allow-return` | Whether players can return back through the portal. | true |
| `teleport-other-players` | Whether other players can access the portal. | true |
| `charge-cost-to-teleporter` | Whether teleporting other players should charge them with teleport-cost. | false |
| `str-no-mark` | Message displayed when the `mark-spell` doesn't have a marked location. | "You have not marked a location to make a portal to." |
| `str-too-far` | Message displayed when you are too far from the marked location. | "You are too far away from your marked location." |
| `str-too-close` | Message displayed when you are too close to the marked location. | "You are too close to your marked location." |
| `str-teleport-cost-fail` | Message displayed when you don't have enough reagents to pass through the portal. | "" |
| `str-teleport-cooldown-fail` | Message displayed when your portal is on cooldown and you try to go through it. | "" |

# Example:

```yaml
portal:
    spell-class: ".instant.PortalSpell"
    mark-spell: "mark"
    duration: 400
    teleport-cooldown: 1
    min-distance: 10
    max-distance: 0
    allow-return: true
    teleport-cost:
        - mana 10
    charge-cost-to-teleporter: false
    effect-interval: 10  
    str-no-mark: "You have not marked a location to make a portal to."
    str-too-close: "You are too close to your marked location."
    str-too-far: "You are too far away from your marked location."
    effects:
        eff1:
            position: special
            effect: effectlib
            height-offset: 1
            effectlib:
                class: SphereEffect
                particle: VILLAGER_HAPPY
                color: ffffff
                radius: 1
                particles: 20
                iterations: 1
                period: 1
                visibleRange: 150
```
