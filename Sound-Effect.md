**Description:** Plays a Minecraft sound.

* You can use [the Soundboard resource](https://mhaprodigy.uk/soundboard/) to assist you in setting up this effect.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/SoundEffect.java)

### Configuration:
| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `sound` | Sound name. Can be a resource pack's sound name. | String | random.pop |
| `volume` | The volume of the sound. | Float | `1` |
| `pitch` | The pitch of the sound. (0-2) | Float | `1` |
| `category` | Define a [sound category](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/SoundCategory.html). | String | master |

### Example:
```yaml
sound:
    spell-class: ".instant.DummySpell"
    effects:
      Sound:
        position: target
        effect: sound 
        sound: entity.zombie_villager.converted
        volume: 4
        pitch: 0.8
```