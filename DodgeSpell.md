[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/DodgeSpell.java)

```yml
spell-class: ".buff.DodgeSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that makes the entity dodge an incoming [[Particle Projectile Spell]].

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the entity dodges a projectile.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `distance` | Distance away from the projectile where the player will be teleported. | 2 | yes |
| `spell-before-dodge` | [Sub-spell](Spell-chaining#sub-spells) to be cast at the caster location before the dodge. | `""` | no |
| `spell-after-dodge` | [Sub-spell](Spell-chaining#sub-spells) to be cast at the caster location after the dodge. | `""` | no |

This spell supports [[Spell Filter]] options (loaded via `getConfigSpellFilter()`).

# Example:
```yaml
dodge:
    spell-class: ".buff.DodgeSpell"
    toggle: true
    duration: 20
    distance: 2
    spells:
        - particleProjectileSpellName
```
