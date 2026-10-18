[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/ForgetSpell.java)

```yml
spell-class: ".command.ForgetSpell"
```

# Description
Makes a player forget a learned spell (or all spells with `*`). Self-forget: `/cast forget <spell>`. With the advanced forget permission: `/cast forget <player> <spell>`.

Supports console casting to make another player forget a spell.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `allow-self-forget` | Whether a player may forget their own spells without naming a target. | true | no |
| `str-usage` | Usage / invalid-args message. | Usage: /cast forget <target> <spell> | no |
| `str-no-spell` | Message when the spell name is invalid. | You do not know a spell by that name. | no |
| `str-no-target` | Message when the target player cannot be found. | No such player. | no |
| `str-reset-self` | Message when the caster forgets all spells (`*`). | You have forgotten all of your spells. | no |
| `str-doesnt-know` | Message when the target does not know that spell. | That person does not know that spell. | no |
| `str-cast-target` | Message sent to the target when someone else makes them forget a spell. `%a` = actor, `%s` = spell. | %a has made you forget the %s spell. | no |
| `str-reset-target` | Message when resetting another player's entire spellbook. `%t` = target. | You have reset %t's spellbook. | no |
| `str-cast-self-target` | Message when the caster forgets a single spell. `%s` = spell. | You have forgotten the %s spell. | no |

# Example:

```yml
forget:
    spell-class: ".command.ForgetSpell"
    allow-self-forget: true
```
