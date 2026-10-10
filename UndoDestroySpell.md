[Source Code (removed; last revision)](https://github.com/Team-Sneakymouse/MagicSpells/blob/3cf9fa6032e1aa1895a3edb671e7287d9ed95e13/core/src/main/java/com/nisovin/magicspells/spells/targeted/UndoDestroySpell.java)

```yml
spell-class: ".targeted.UndoDestroySpell"
```

# Description
A targeted spell that undoes DestroySpells near a targeted location. This only affects DestroySpells that have a duration.

> **Deprecated / removed:** `UndoDestroySpell` was removed from this fork (DestroySpell duration rework). Prefer [[UndoSpell]]. Last source: [3cf9fa6](https://github.com/Team-Sneakymouse/MagicSpells/blob/3cf9fa6032e1aa1895a3edb671e7287d9ed95e13/core/src/main/java/com/nisovin/magicspells/spells/targeted/UndoDestroySpell.java).

Options and ConfigData below match that last committed source (`getConfigDataFloat` for `radius`; other keys static).

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | Radius of the spell. | 10 | yes |
| `point-blank` | Should the spell search for destroyed blocks at the caster's location? | true | no |
| `power-affects-radius` | Should the radius be affected by the spell's power? | true | no |
| `search-mode` | Whether the radius detects destroyed block sources (`source`), landed blocks thrown by a DestroySpell (`target`), or `both`. The undo always affects both source and target; this only controls which coordinates are detected. | both | no |
| `destroy-spells` | Internal names of the destroy spells. If left blank, it will affect all DestroySpells. | null | no |

# Example:

```yaml
undoDestroy:
    spell-class: ".targeted.UndoDestroySpell"
    point-blank: true
    radius: 5
    search-mode: both
    destroy-spells:
        - destroy1
```
