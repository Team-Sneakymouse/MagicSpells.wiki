[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/SilenceSpell.java)

```yml
spell-class: ".targeted.SilenceSpell"
```

# Description
A targeted spell that takes away the target's ability to cast spells.

This spell depends on the [[Spell Filter]] options.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `str-silenced` | String message sent to any player who is silenced. | "You are silenced!" | no |
| `duration` | How long, in ticks, the silence lasts. | 200 | yes |
| `prevent-cast` | Whether to stop the target from casting spells. | true | no |
| `prevent-chat` | Whether to stop the target from using chat. | false | no |
| `prevent-commands` | Whether to stop the target from using commands. | false | no |
| `notify-helper-spells` | Whether denied helper-spell casts should notify the silenced player with `str-silenced`. | false | no |
| `notify-passive-spells` | Whether denied passive-spell casts should notify the silenced player with `str-silenced`. | false | no |
| `power-affects-duration` | Whether spell power affects duration. | true | yes |
| `spell-on-denied-cast` | [Sub-spell](Spell-chaining#sub-spells) to cast whenever the target's spell was silenced. | "" | no |
| `spell-on-denied-chat` | [Sub-spell](Spell-chaining#sub-spells) to cast whenever the target's chat was silenced. | "" | no |
| `spell-on-denied-command` | [Sub-spell](Spell-chaining#sub-spells) to cast whenever the target's command was silenced. | "" | no |

# Example:

```yaml
Silence:
    spell-class: ".targeted.SilenceSpell"
    range: 12
    prevent-cast: true
    prevent-chat: false
    prevent-commands: false
    duration: 30
    cooldown: 16
    allowed-spells:
        - list
        - help
    str-silenced: "You are silenced."
```
