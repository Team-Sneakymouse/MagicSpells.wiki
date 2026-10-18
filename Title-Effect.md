**Description:** Plays a title on your screen.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/TitleEffect.java)

### Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `fade-in` | Time it takes for the title to fade in. | 10 | no |
| `stay` | Duration of the title. | 40 | no |
| `fade-out` | Time it takes for the title to fade out. | 10 | no |
| `broadcast` | Defines if this message should be broadcast to all players. | false | no |
| `subtitle` | Subtitle text shown with the title. | "" | no |
| `title` | Title text shown on screen. | "" | no |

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