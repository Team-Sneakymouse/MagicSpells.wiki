[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/ArmorSpell.java)

```yml
spell-class: ".buff.ArmorSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that summons armor for the entity.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment whenever the entity receives damage while wearing the armor buff.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `permanent` | Whether the armor is permanent, or temporary. If permanent, it will be removable, and if temporary, it will not be able to be taken off for the duration. | false | no |
| `replace` | Whether the conjured armor should replace any armor the caster currently has on. If this is not enabled, and there is ANY armor currently equipped, the spell will not be able to be cast. | false | no |
| `revert` | Whether the previous item should be returned to the caster after the buff expires. | false | no |
| `helmet` | The helmet to conjure to the player. Supports [[Magic Items]] and [[Cast-Items]] format. | `""` | yes |
| `chestplate` | The chestplate to conjure to the player. | `""` | yes |
| `leggings` | The leggings to conjure to the player. | `""` | yes |
| `boots` | The boots to conjure to the player. | `""` | yes |
| `offhand` | The offhand item to conjure to the player. | `""` | yes |
| `str-has-armor` | String message to send if the caster already has armor on and replace is not set to true. | `You cannot cast this spell if you are wearing armor.` | no |

# Example:

```yaml
BloodyArmor:
    spell-class: ".buff.ArmorSpell"
    toggle: false
    replace: true
    permanent: false
    duration: 30
    helmet: leather_helmet{name:"&4Bloody Helmet", color:FF0000, enchants:{ blast_protection:2 }}
    chestplate: leather_chestplate{name:"&4Bloody Chestplate", color:FF0000, enchants:{ blast_protection:2 }}
    leggings: leather_leggings{name:"&4Bloody Leggings", color:FF0000, enchants:{ blast_protection:2 }}
    boots: leather_boots{name:"&4Bloody Boots", color:FF0000, enchants:{ blast_protection:2 }}
```
