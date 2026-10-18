[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ResourcePackSpell.java)

```yml
spell-class: ".targeted.ResourcePackSpell"
```

# Description
A targeted spell that sends a resource pack request to the player.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `url` | URL of the resource pack. | null | no |
| `hash` | Hash of the resource pack. | null | no |
| `hash-variable` | The name of the global string variable that stores the resource pack hash. If both this and `hash` are specified, then `hash-variable` will be used. | null | no |
| `prompt` | The optional custom prompt message to be shown to the client. | "" | no |
| `required` | Whether or not the resource pack should be required. If `true`, the client will be disconnected when it declines to use the resource pack. | false | no |
