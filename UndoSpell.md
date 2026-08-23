[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/UndoSpell.java)

```yml
spell-class: ".targeted.UndoSpell"
```

# Description:

A targeted spell that undoes temporary block changes registered with the Altered Block Manager near a location. This includes temporary effects from spells such as ReplaceSpell, DestroySpell, WallSpell, PulserSpell, ThrowBlockSpell, EntombSpell, BombSpell, MaterializeSpell, CarpetSpell, FireballSpell, PasteSpell, WalkwaySpell, LilywalkSpell, FrostwalkSpell, and similar temporary placers. Permanent block edits (duration / undo-delay of 0 with no other temporary tracking) are not affected.

Temporary altered blocks also spawn a persistent Marker entity that stores the original BlockData and, when applicable, tile data (sign text, container contents, lectern books, spawners, banner patterns) under `magicspells:altered_block_state`. If the server stops without a clean MagicSpells unload, those markers remain in the world; on chunk load, any orphan markers (not known to the current session) restore that BlockData and tile data, then remove themselves.

For undoing an entire PasteSpell cast at once (not a location radius), use [[UndoPasteSpell]] instead.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `radius` | Radius of the spell. | 10 |
| `point-blank` | Should the spell search for changed blocks at the caster's location? | true |
| `power-affects-radius` | Should the radius be affected by the spell's Power? | true |
| `apply-physics` | Should a block update be forced when the change is undone? | true |
| `spells` | Internal names of spells whose temporary changes to undo. If omitted or empty, all Altered Block Manager changes in the radius are undone. | null |

# Example:

```yaml
undo:
    spell-class: ".targeted.UndoSpell"
    point-blank: true
    radius: 5
    spells:
        - replace1
    effects:
        fireworks1:
            position: caster
            effect: fireworks
            flicker: yes
            trail: no
            colors: F247BA,F247BA,F247BA
            fade-colors: 43A8BD,43A8BD,43A8BD
            y-offset: 1
            flight: 1
        fireworks2:
            position: target # Target position effects will play at the changed block
            effect: fireworks
            flicker: yes
            trail: no
            colors: 000000,000000,000000
            fade-colors: 000000,000000,000000
            y-offset: 1
            flight: 1
        fireworks3:
            position: special # Special position effects will play at the targeted location (or the casters location if cast with point-blank)
            effect: fireworks
            flicker: yes
            trail: no
            colors: FFFFFF,FFFFFF,FFFFFF
            fade-colors: FFFFFF,FFFFFF,FFFFFF
            y-offset: 1
            flight: 1
```
