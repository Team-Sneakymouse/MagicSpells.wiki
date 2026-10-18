[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/AutoPickupSpell.java)

```yml
spell-class: ".AutoPickupSpell"
```

# Description
A passive spell that automatically converts picked up items into variable values. When a player picks up configured items, they are converted to variable points based on the configured multiplier, respecting the variable's maximum capacity. Items are partially or fully consumed during the conversion process.

**Note:** This spell cannot be cast directly - it only responds to item pickup events. Players must have the spell in their spellbook for it to activate.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `supress-pickup-sound` | If set to true, suppresses the pickup sound when items are converted. | false | yes |
| `options` | A section with multiple [pickup option](#option-configuration) sections. The key can be named whatever. | | no |

## Option configuration:

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `item` | Magic item that triggers this pickup option. Uses the [[Cast Items]] format. | | yes |
| `variable` | The name of the variable to modify when items are picked up. Must be a PlayerVariable or GlobalVariable. | | yes |
| `multiplier` | Multiplier for converting item count to variable value. For example, a multiplier of 10 means each item adds 10 to the variable. | 1 | yes |
| `modifiers` | [[Modifiers]] which determine whether this pickup option activates for the player. | | no |

# Behavior:

- **Capacity Checking**: The spell calculates how many items can be converted without exceeding the variable's maximum value
- **Partial Conversion**: If the variable can't hold the full conversion value, only part of the item stack is converted
- **Item Consumption**: Converted items are removed from the world or reduced in quantity
- **Sound Effects**: Plays pickup sound unless suppressed
- **Spell Effects**: Plays configured spell effects at the pickup location
- **Priority**: Only the first matching option is processed per pickup event

# Examples:
```yaml
autoPickupSPell:
    spell-class: ".AutoPickupSpell"
    supress-pickup-sound: false
    options:
        stone:
            item: "stone"
            variable: "bank_stone"
            multiplier: 1
        paladin-runeblade:
            item: "paladin-runeblade"
            variable: "bank_runeblades"
            multiplier: 2.0
            modifiers:
                - variable should_bank_runeblades=1 required
    effects:
        fireworks:
            position: caster
            effect: fireworks
            flicker: yes
            trail: no
            colors: F247BA,F247BA,F247BA
            fade-colors: 43A8BD,43A8BD,43A8BD
            y-offset: 1
            flight: 1
```
