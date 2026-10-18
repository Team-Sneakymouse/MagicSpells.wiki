[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/SummonSpell.java)

```yml
spell-class: ".targeted.SummonSpell"
```

# Description
A targeted spell that summons a player to your location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `max-accept-delay` | Max accept delay (in ticks). | 90 | no |
| `require-exact-name` | Does the spell require the exact player name? | false | no |
| `require-acceptance` | Does the spell require the player's acceptance? | true | no |
| `str-usage` | Message sent to the caster when the spell is used incorrectly. | "Usage: /cast summon <playername>, or /cast summon \nwhile looking at a sign with a player name on the first line." | no |
| `accept-command` | Accept command name (without leading slash). | accept | no |
| `str-summon-pending` | Message sent to the summoned player while waiting. | "You are being summoned! Type /accept to teleport." | no |
| `str-summon-expired` | Message sent when the summon expires. | "The summon has expired." | no |
| `str-summon-accepted` | Message sent when the target accepts the summon. | "You have been summoned." | no |

# Example:

```yaml
summon_helper:
    spell-class: ".targeted.SummonSpell"
    require-exact-name: false
    require-acceptance: true
    max-accept-delay: 90
    accept-command: accept
    str-no-target: Target player not found.
```
