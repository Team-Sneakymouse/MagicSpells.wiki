[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/TagEntitySpell.java)

```yml
spell-class: ".targeted.TagEntitySpell"
```

# Description:

Manages scoreboard tags of the targeted entity.

# Configuration:

| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `tag` | Defines the tag name. Supports variable replacement (of caster's variables). | String | "" |
| `operation` | Valid operations: `add` (or `insert`), `remove` (or `take`), and `clear`. | String | add |
