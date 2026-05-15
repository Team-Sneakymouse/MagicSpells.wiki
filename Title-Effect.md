**Description:** Plays a title on your screen.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/TitleEffect.java)

### Configuration:
| Option | Description | Default Value |
|---|---|---|
| `fade-in` | Time it takes for the title to fade in. | 10 |
| `stay` | Duration of the title. | 40 |
| `fade-out` | Time it takes for the title to fade out. | 10 |
| `broadcast` | Defines if this message should be broadcast to all players. | false |

### Example:
```yaml
title:
    spell-class: ".instant.DummySpell"
    effects:
        titleeffect:
          position: caster
          effect: title
          title:
          subtitle: "&4> &c&lYou have been killed. &4<"
          fade-in: 5
          stay: 40
          fade-out: 5
```