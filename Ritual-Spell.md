[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/RitualSpell.java)

```yml
spell-class: ".instant.RitualSpell"
```

# Description
Instant spell. The ritual spell allows you to create spells that must be cast by more than one person. It works well for spells that might be normally too powerful. A person casts the spell to begin the ritual, then anyone nearby can right click on the caster to join the ritual. Movement by any participant will interrupt the ritual. Once the ritual is complete, if there were enough participants the spell will be activated. This spell does nothing on its own, it just casts another spell upon completion.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `ritual-duration` | The duration of the ritual, in server ticks. | 200 | yes |
| `tick-interval` | How often the ritual updates, in server ticks. This affects how often the experience bar updates and how often it checks for player movement. | 5 | yes |
| `effect-interval` | How often to apply spell effects, in server ticks. This should be a multiple of tick-interval to work properly. | 20 | yes |
| `req-participants` | The number of ritual participants required for the ritual to be successful. | 3 | yes |
| `set-cooldown-for-all` | If this is true, all players who participate in the ritual will have their cooldown set for the ritual spell as well. | true | no |
| `show-progress-on-exp-bar` | Whether to show the ritual's progress on the experience bar. | true | no |
| `set-cooldown-immediately` | If this is true, the cooldown for the spell will begin at the beginning of the ritual. If this is false, the cooldown will not start until the end of the ritual, and only if the spell was successful. | true | no |
| `need-spell-to-participate` | Whether a participant needs to know the spell to participate in the ritual. | false | no |
| `charge-reagents-immediately` | If this is true, the reagents for the spell will be removed from the caster at the beginning of the ritual. If this is false, they will be removed at the end, and only if the spell was successful. | true | no |
| `spell` | The internal name of the spell to cast when the ritual is complete. | "" | no |
| `str-ritual-left` | Message sent to someone who leaves an already-started ritual. | "" | no |
| `str-ritual-joined` | Message sent to someone who joins an already-started ritual. | "" | no |
| `str-ritual-success` | Message sent to all participants when the ritual is successful. | "" | no |
| `str-ritual-interrupted` | Message sent to all participants when the ritual is interrupted by movement. | "" | no |
| `str-ritual-failed` | Message sent to all participants when the ritual completes but fails (not enough participants). | "" | no |

# Example:

```yaml
summon_helper:
    spell-class: ".targeted.SummonSpell"
    can-cast-with-item: false
    can-cast-by-command: false
    require-exact-name: false
    require-acceptance: true
    max-accept-delay: 90
    accept-command: accept
    str-usage: |
        Usage: /cast summon <playername>, or /cast summon 
        while looking at a sign with a player name on the first line.
    str-no-target: Target player not found.
    str-summon-pending: You are being summoned! Type /accept to teleport.
    str-summon-accepted: You have been summoned.
    str-summon-expired: The summon has expired.
summon:
    spell-class: ".instant.RitualSpell"
    name: summon
    spell-icon: portal
    description: Summon another player to your position. This ritual requires 3 participants.
    cast-item: stick
    cooldown: 300
    ritual-duration: 200
    req-participants: 3
    charge-reagents-immediately: true
    set-cooldown-immediately: true
    set-cooldown-for-all: true
    spell: summon_helper
    tick-interval: 5
    effect-interval: 20
    cost:
        - mana 75
        - redstone 3
        - iron_ingot 3
    str-cost: 75 mana, 3 redstone, and 3 iron bars
    str-cast-self: You begin a summoning ritual.
    str-cast-others: "%a has begun a summoning ritual. Right-click to participate."
    str-ritual-joined: You have joined the summoning ritual.
    str-ritual-success: The summoning ritual is a success!
    str-ritual-interrupted: The summoning ritual has been interrupted.
    str-ritual-failed: The summoning ritual has failed.
```
