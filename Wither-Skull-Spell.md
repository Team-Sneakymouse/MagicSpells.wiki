Projectile Spell that shoots a wither skull in the direction the caster is facing.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

## Configuration
| Option | Description | Default Value |
|---|---|---|
| `charged` | Relating to the Charged Wither Skull | false |
| `velocity` | How fast the projectile travels. | 2.0 |

## Example:
```yaml
witherskull:
    spell-class: ".instant.WitherSkullSpell"
    charged: false
    velocity: 2.0
```