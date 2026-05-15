[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/FireballSpell.java)

```yml
spell-class: ".targeted.FireballSpell"
```

# Description:

A targeted spell that launches a fireball from the player.

# Configuration:

| Option | Description | Default Value |
|---|---|---|
| `explosion-size` | How large the explosion should be. Typical use won't require a number higher than 3. | 0 |
| `damage-multiplier` | How much damage the fireball should do. Not a set number, actual amount of damage scales exponentially with the number. | 0 |
| `no-explosion-damage` | How much damage to do if the explosion has been disabled. | 5 |
| `no-explosion-damage-range` | The area to deal the damage of the no-explosion-damage option. | 3 |
| `no-fire` | Whether the fireball should cause fires where it hits. | true |
| `no-explosion` | Whether the fireball should cause an explosion where it hits. | true |
| `check-plugins` | Whether the spell should check damage related plugins. | true |
| `small-fireball` | If true, will use a blaze fireball instead of a ghast fireball. | false |
| `gravity` | Whether or not to apply gravity to the fireball. | false |
| `no-explosion-effect` | Whether to completely disable the resulting explosion from the fireball. | true |
| `require-entity-target` | Whether or not to require a target. | false |
| `do-offset-targeting-corrections` | Whether to correct the targeting when using offset. | true |
| `use-relative-cast-location-offset` | Whether or not to use relative cast position. | false |
| `use-absolute-cast-location-offset` | Whether or not to use absolute cast position. | false |
| `relative-cast-position-offset` | The offset of the fireball relative to the caster. | 0,0,0 |
| `absolute-cast-position-offset` | The offset to use from the caster(?). | 0,0,0 |

# Example:

```yaml
fireball:
    spell-class: ".targeted.FireballSpell"
    name: fireball
    spell-icon: fireball
    description: Throw a fiery ball of destruction.
    cast-item: blaze_rod
    cooldown: 5
    range: 30
    require-entity-target: false
    can-target: players,monsters
    check-plugins: true
    damage-multiplier: 3
    small-fireball: true
    no-fire: false
    no-explosion: false
    no-explosion-effect: true
    no-explosion-damage: 5
    no-explosion-damage-range: 3
    cost: 
        - mana 10
    str-cost: 10 mana
    str-no-target: You cannot throw a fireball there.
    str-cast-self: You throw a fiery ball of destruction!
    str-cast-others: "%a throws a fiery ball of destruction!"
```
