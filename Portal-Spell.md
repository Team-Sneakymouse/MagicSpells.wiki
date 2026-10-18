[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/PortalSpell.java)

```yml
spell-class: ".instant.PortalSpell"
```

# Description
Instant Spell that opens a portal to your marked location for a short time, which can be used multiple times by other players.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `mark-spell` | Internal name of the mark spell. Blank/omitted means no mark spell (no invalid-spell warning). | "" | no |
| `second-mark-spell` | Internal name of the second mark spell. If blank/empty, the caster's current location is used. | "" | no |
| `teleport-cost` | Cost of each teleportation, [reagent list](Other-Data-Types#reagents). | null | no |
| `duration` | Duration of the portal (in ticks). | 400 | yes |
| `min-distance` | Minimum distance between the marks. | 10 | yes |
| `max-distance` | Maximum distance between the marks. | 0 | yes |
| `effect-interval` | Interval between playing effects at the portal's location (in ticks). | 10 | yes |
| `teleport-cooldown` | Cooldown before each teleportation (in seconds). | 5.0 | yes |
| `start-teleport-cooldown` | Initial teleport cooldown when the portal is created (in seconds). Defaults to the same value as `teleport-cooldown`. | same as `teleport-cooldown` | yes |
| `vert-radius` | Vertical radius of the portal. | 1 | yes |
| `horiz-radius` | Horizontal radius of the portal. | 1 | yes |
| `allow-return` | Whether players can return back through the portal. | true | yes |
| `teleport-other-players` | Whether other players can access the portal. | true | yes |
| `charge-cost-to-teleporter` | Whether teleporting other players should charge them with teleport-cost. | false | yes |
| `str-no-mark` | Message displayed when the `mark-spell` doesn't have a marked location. | You have not marked a location to make a portal to. | no |
| `str-too-far` | Message displayed when you are too far from the marked location. | You are too far away from your marked location. | no |
| `str-too-close` | Message displayed when you are too close to the marked location. | You are too close to your marked location. | no |
| `str-teleport-cost-fail` | Message displayed when you don't have enough reagents to pass through the portal. | "" | no |
| `str-teleport-cooldown-fail` | Message displayed when your portal is on cooldown and you try to go through it. | "" | no |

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
