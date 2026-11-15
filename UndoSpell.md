[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/UndoSpell.java)

```yml
spell-class: ".targeted.UndoSpell"
```

# Description
A targeted spell that undoes temporary block changes registered with the Altered Block Manager near a location. This includes temporary effects from spells such as ReplaceSpell, DestroySpell, WallSpell, PulserSpell, ThrowBlockSpell, EntombSpell, BombSpell, MaterializeSpell, CarpetSpell, FireballSpell, PasteSpell, WalkwaySpell, LilywalkSpell, FrostwalkSpell, and similar temporary placers. Permanent block edits (duration / undo-delay of 0 with no other temporary tracking) are not affected.

Temporary altered blocks also spawn a persistent Marker entity that stores the original BlockData and, when applicable, tile data (sign text, container contents, lectern books, spawners, banner patterns) under `magicspells:altered_block_state`. If the server stops without a clean MagicSpells unload, those markers remain in the world; on chunk load, any orphan markers (not known to the current session) restore that BlockData and tile data, then remove themselves.

For undoing an entire PasteSpell cast at once (not a location radius), use [[UndoPasteSpell]] instead.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `radius` | Radius of the spell. | 10 | yes |
| `point-blank` | Should the spell search for changed blocks at the caster's location? | true | no |
| `power-affects-radius` | Should the radius be affected by the spell's power? | true | yes |
| `apply-physics` | Should a block update be forced when the change is undone? | true | no |
| `spells` | Internal names of spells whose temporary changes to undo. If omitted or empty, all Altered Block Manager changes in the radius are undone. | null | no |
| `causes` | Only undo changes with one of these causes (`damage`, `explosion`, `fire`, `decoration`; see `block-causes` in [[Spell Configuration]]). `damage` also matches `explosion` and `fire`. Combined with `spells`, a change must match both. If omitted or empty, causes are not checked; if every entry is invalid, the spell undoes nothing. | null | no |

# Example:

```yaml
undo:
    spell-class: ".targeted.UndoSpell"
    point-blank: true
    radius: 5
    spells:
        - replace1
```

Mend damage of any kind (including explosions and fire) instead of listing spells:

```yaml
wrench-undo:
    spell-class: ".targeted.UndoSpell"
    point-blank: false
    radius: 3
    causes:
        - damage
```
