[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/SpawnTntSpell.java)

```yml
spell-class: ".targeted.SpawnTntSpell"
```

# Description:

A targeted spell that spawns TNT at the target location.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `fuse` | Fuse time (in ticks). | 20 |
| `velocity` | Velocity of the tnt. | 0 |
| `up-velocity` | Up velocity of the tnt. | 0 |
| `cancel-gravity` | Should the tnt cancel gravity? | false |
| `cancel-explosion` | Should the tnt cancel its explosion? | false |
| `prevent-block-damage` | Prevent block damage? | false |
| `spell` | [Sub-spell](Spell-chaining#sub-spells) to cast at the TNT's explode location. | "" |

# Example:

```yaml
tnt:
    spell-class: ".targeted.SpawnTntSpell"
    range: 20
    fuse: 40
    velocity: 0
    preven-block-damage: true
```
