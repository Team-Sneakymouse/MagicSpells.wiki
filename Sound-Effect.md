**Description:** Plays a Minecraft sound.

* You can use [the Soundboard resource](https://mhaprodigy.uk/soundboard/) to assist you in setting up this effect.

[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/SoundEffect.java)

### Configuration:

> **Shared options:** [[Spell Effects]] (positions / general effect keys). This page lists only options this effect type owns.

| Option | Description | Type | Default | ConfigData |
|---|---|---|---|---|
| `sound` | Sound name. Can be a resource pack's sound name. | String | random.pop | yes |
| `volume` | The volume of the sound. | Float | `1` | yes |
| `pitch` | The pitch of the sound. (0-2) | Float | `1` | yes |
| `category` | Define a [sound category](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/SoundCategory.html). | String | master | yes |
| `broadcast` | If true, plays for all online players. | Boolean | false | no |
| `resolve-category-per-player` | If true, re-resolve `category` per listener when broadcasting. | Boolean | false | no |
| `resolve-pitch-per-player` | If true, re-resolve `pitch` per listener when broadcasting. | Boolean | false | no |
| `resolve-sound-per-player` | If true, re-resolve `sound` per listener when broadcasting. | Boolean | false | no |
| `resolve-volume-per-player` | If true, re-resolve `volume` per listener when broadcasting. | Boolean | false | no |
| `target` | Who receives the personal effect (`position`, `caster`, or `target`). | String | position | yes |
| `use-listener-as-target` | If true, treat the listening player as the spell target when resolving values. | Boolean | false | no |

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