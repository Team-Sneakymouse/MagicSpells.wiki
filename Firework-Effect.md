**Description:** Plays a firework explosion¸.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/FireworksEffect.java)

### Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `flicker` | Whether the firework should flicker | no | no |
| `trail` | Should the firework have a trail? | no | no |
| `colors` | a list of hexadecimal colors for the explosion (example: `ffffff,000000`) | FF0000 | no |
| `fade-colors` | a list of hexadecimal colors for the after fading of the explosion (example: `ffffff,000000`) | FF0000 | no |
| `flight` | How long should the firework fly before exploding | 0 | yes |
| `type` | Firework effect type index (0–4). | 0 | yes |

### Example:
```yaml
effects:
  0:
    position: caster
    effect: fireworks
    flicker: no
    trail: no
    colors: 0700D6
    fade-colors: 28672
```