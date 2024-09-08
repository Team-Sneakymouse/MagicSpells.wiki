[Source Code](https://github.com/MomoPewpew/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/UndoReplaceSpell.java)

```yml
spell-class: ".targeted.UndoReplaceSpell"
```

# Description:

A targeted spell that undoes ReplaceSpells near a targeted location. This only affects ReplaceSpells that have a duration.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `radius` | Radius of the spell. | 10 |
| `point-blank` | Should the spell search for Replaced blocks at the caster's location? | true |
| `power-affects-radius` | Should the radius be affected by the spell's Power? | true |
| `apply-physics` | Should a block update be forced when the replace is undone? | true |
| `replace-spells` | Internal name of the replace spells. If left blanc, it will affect all ReplaceSpells. | null |

# Example:

```yaml
undoReplace:
    spell-class: ".targeted.UndoReplaceSpell"
    point-blank: true
    radius: 5
    replace-spells:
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
