[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/ResourcePackSpell.java)

```yml
spell-class: ".targeted.ResourcePackSpell"
```

# Description:

A targeted spell that sends a resourcepack request to the player.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `url` | Url of the resourcepack. | `null` |
| `hash` | Hash of the resourcepack. | `null` |
| `hash-variable` | The name of the globalstring variable that stores the resource pack hash. If both this and `hash` are specified, then the `hash-variable` will be used. | `null` |
| `required` | Whether or not the resource pack should be required to join the server. If `true`, the client will be disconnected from the server when it declines to use the resource pack. | `false` |
| `prompt` |  The optional custom prompt message to be shown to client. | `""` |
