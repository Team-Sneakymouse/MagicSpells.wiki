[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/OffsetLocationSpell.java)

```yml
spell-class: ".targeted.OffsetLocationSpell"
```

# Description
A targeted spell that casts other targeted spells at an offset.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `relative-offset` | The offset to use relative to the player. | `0,0,0` | no |
| `absolute-offset` | A hard offset related to the player's coordinates, not where they're looking. | `0,0,0` | no |
| `forced-pitch` | Whether the targeted location should have a specific pitch. If unspecified, the pitch of the caster is used instead. | 0 (only if set) | no |
| `spell` | [Sub-spell](Spell-chaining#sub-spells) to cast at an offset. | "" | no |

# Example:

```yaml
Meteor:
    spell-class: ".TargetedMultiSpell"
    require-entity-target: false
    spells:
        - OffsetLocation
OffsetLocation:
    spell-class: ".targeted.OffsetLocationSpell"
    relative-offset: 0,10,0
    spell: MaterializeMagma
MaterializeMagma:
    spell-class: ".targeted.MaterializeSpell"
    block-type: magma_block
    falling: true
    apply-physics: true
    play-break-effect: true
```
