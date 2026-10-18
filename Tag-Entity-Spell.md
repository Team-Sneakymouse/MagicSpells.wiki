[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/TagEntitySpell.java)

```yml
spell-class: ".targeted.TagEntitySpell"
```

# Description
Manages scoreboard tags of the targeted entity.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `tag` | Tag name. Supports variable replacement of the caster's variables. | null | no |
| `operation` | Valid operations: `add` (or `insert`), `remove` (or `take`), and `clear`. | add | no |
