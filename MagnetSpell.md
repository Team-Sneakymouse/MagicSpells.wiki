[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/MagnetSpell.java)

```yml
spell-class: ".instant.MagnetSpell"
```

# Description
Instant spell. A spell that pulls nearby items to you.

Each cast affects at most `max-targets` eligible dropped item entities. This applies to both caster-centered and location-targeted casts.

The spell makes one full-radius entity query and groups eligible items into eight nested boxes with half-widths of `1/8`, `2/8`, and so on up to the effective radius. Inner boxes take priority. Within each group, items keep the query's order, rather than being sorted by exact distance. The effective radius includes spell-power scaling and the global radius limit.

Items outside the selection receive no pickup-delay, gravity, movement, teleport, or projectile-effect changes. The limit bounds affected items, not the cost of the full-radius query.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | Radius of the magnet spell. | 5 | yes |
| `velocity` | The velocity the items are being pulled at. | 1 | yes |
| `max-targets` | Maximum number of eligible dropped item entities affected per cast. Zero or negative values affect no items. | 100 | yes |
| `teleport-items` | Whether to teleport the items to you or not (ignores velocity). | false | no |
| `force-pickup` | Whether to force the pickup of the items or not. | false | no |
| `remove-item-gravity` | Whether to remove gravity from items or not. | false | no |
| `power-affects-radius` | Whether spell power scales the radius. | true | yes |
| `power-affects-velocity` | Whether spell power scales velocity. | true | yes |
| `resolve-velocity-per-item` | Whether velocity ConfigData is resolved once per item rather than once per cast. | false | no |

# Example:

```yaml
magnet:
  spell-class: ".instant.MagnetSpell"
  name: magnet
  cooldown: 2
  cast-item: stick
  cost:
    - mana 20
    - coal 1
  str-cost: "20 mana, 1 coal"
  radius: 5
  max-targets: 100
  velocity: 1
  teleport-items: false
  force-pickup: false
  remove-item-gravity: false
```
