[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/buff/FrostwalkSpell.java)

```yml
spell-class: ".buff.FrostwalkSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description:
A buff spell that turns water source blocks beneath the entity into ice, similar to frost walker enchants, only customizable size.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the entity moves.

# Configuration:

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `size` | The size of the circle that freezes. | 2 | yes |
| `leave-frozen` | Whether to make the ice the caster creates permanent. | false | no |

Shared buff options: [[Buff Spell]]. Shared base options: [[Spell Configuration]].

# Example:
```yaml
Frostwalker:
    spell-class: ".buff.FrostwalkSpell"
    size: 2
    leave-frozen: true
    duration: 5
```
