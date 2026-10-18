[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/ManaRegenSpell.java)

```yml
spell-class: ".buff.ManaRegenSpell"
```

# Targeting:
This spell can only be cast by/on players.

# Description
A buff spell that increases the player's mana regen rate.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment on mana regen event.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `regen-mod-amt` | The amount of additional mana to receive each mana regen tick. | 3 | yes |

# Example:
```yaml
ManaRegen:
    spell-class: ".buff.ManaRegenSpell"
    description: Increase mana regeneration for a time.
    cooldown: 300
    duration: 60
    regen-mod-amt: 3
    str-cast-self: Your thoughts race and flow with ease!
    str-fade: Your mind returns to normal.
```
