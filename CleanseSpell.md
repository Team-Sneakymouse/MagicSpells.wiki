[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/CleanseSpell.java)

```yml
spell-class: ".targeted.CleanseSpell"
```

# Description:

Targeted spell. Removes debuffs/buffs and Spells like buffs, stuns, etc.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `remove` | List of spells or [status effects](https://minecraft.gamepedia.com/Status_effect) to remove. | "fire", "hunger", "poison", "wither" |

* To remove spells use those prefixes:
  * `dot:spellName`
  * `stun:spellName`
  * `buff:spellName`
  * `orbit:spellName`
  * `silence:spellName`
  * `levitate:spellName`
  * `loop:spellName`
* If you want to remove all spells of a certain type use `*` instead of the spell name.

# Example:

```yaml
cleanse:
    spell-class: ".targeted.CleanseSpell"
    name: cleanse
    cast-item: stick
    cooldown: 10
    target-self: true
    remove:
        - fire
        - slowness
```
