[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/ext/VoiceEffectSpell.java)

```yml
spell-class: ".buff.ext.VoiceEffectSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
While this buff is active, the target's outgoing Simple Voice Chat audio is processed by
[SneakyConfigurableVoice](https://github.com/Team-Sneakymouse/SneakyConfigurableVoice): either a **named preset**
from that plugin's `config.yml` (`presets:`), or an inline **voice-effect chain**. When the buff ends, those effects are
cleared for the target.

**SneakyConfigurableVoice is required for this spell!**

Assignments are last-writer-wins on the voice plugin (same UUID). Another plugin or spell that also sets voice effects
for the same player can overwrite or clear this buff's chain.

Configure **either** `preset` **or** `voice-effects`, not both. A constant blank `preset` with no `voice-effects` list
fails to load. The key is `voice-effects` (not `effects`) so it does not collide with the shared graphical [[Spell Effects]] section.

# [Buff Uses:](Buff-Spell#uses)
The buff spell doesn't have **Uses**.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `preset` | Name of a SneakyConfigurableVoice config preset (e.g. `radio`). Ignored when `voice-effects` is set. | `""` | yes |
| `voice-effects` | Ordered list of voice effect stages (same shape as SneakyConfigurableVoice presets). Each entry needs `type` plus typed params (`cutoffHz`/`hz`, `ratio`, `drive`, `bits`/`downsample`, `rateHz`/`depth`, `delayMs`/`feedback`/`mix`, `room`/`damping`/`mix`, or `p0`/`p1`/`p2`). | null | no |

Supported `type` values: `HIGH_PASS`, `LOW_PASS`, `GAIN`, `DISTORTION`, `BITCRUSH`, `TREMOLO`, `ECHO`, `REVERB`, `PITCH`.

# Example:

```yaml
RadioVoice:
    spell-class: ".buff.ext.VoiceEffectSpell"
    name: "Radio Voice"
    toggle: true
    duration: 60
    preset: radio

DemonVoice:
    spell-class: ".buff.ext.VoiceEffectSpell"
    name: "Demon Voice"
    toggle: true
    duration: 30
    voice-effects:
        - type: PITCH
          ratio: 0.7
        - type: DISTORTION
          drive: 8
        - type: LOW_PASS
          cutoffHz: 2800
```
