[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/GateSpell.java)

```yml
spell-class: ".instant.GateSpell"
```

# Description
Instant spell. Teleports you to the existing world and defined coordinates; both world and coordinates are case-sensitive. Use `SPAWN` instead of coordinates for the highest y-value safe location or `EXACTSPAWN` for the exact spawn coordinates, including y-value, or `CURRENT`.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `world` | Specify which world you would tp to. | `CURRENT` | yes |
| `coordinates` | Coordinates to teleport to. | `SPAWN` | yes |
| `str-gate-failed` | What to say when the teleport fails. | Unable to teleport. | no |

# Examples:

```yaml
Gate:
  spell-class: ".instant.GateSpell"
  name: Gate
  cast-item: book
  cooldown: 50
  cost:
    - mana 10
  str-cost: "10 mana."
  world: CURRENT
  coordinates: SPAWN
  str-gate-failed: "Unable to teleport."
```

Another format for it is this — just replace the x,y,z with actual numbers; yaw and pitch are optional:
```yaml
Gate:
  spell-class: ".instant.GateSpell"
  name: Gate
  cast-item: book
  cooldown: 50
  cost:
    - mana 10
  str-cost: "10 mana."
  world: CURRENT
  coordinates: "x,y,z,yaw,pitch"
  str-gate-failed: "Unable to teleport."
```
