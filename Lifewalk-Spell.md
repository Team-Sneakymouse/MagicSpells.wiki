[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/buff/LifewalkSpell.java)

```yml
spell-class: ".buff.LifewalkSpell"
```

# Targeting:
This spell can be cast by/on all living entities.

# Description
A buff spell that causes flowers and shrubbery to grow where you walk.

# [Buff Uses:](Buff-Spell#uses)
Buff spell **Uses** increment on `tick-interval`.

> **Shared options:** [[Spell Configuration]] and [[Buff Spell]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `tick-interval` | How often, in ticks, the spell should update the caster's position to attempt to place more flowers and shrubs. | 15 | no |
| `blocks` | List of `material chance` entries. If omitted, defaults to tall_grass 25, fern 20, poppy 15, dandelion 10, oak_sapling 5. | null (built-in defaults) | no |

# Example:
```yaml
lifewalk:
    spell-class: ".buff.LifewalkSpell"
    name: lifewalk
    description: Flowers grow in your footsteps!
    cast-item: book
    tick-interval: 15
    blocks:
        - dandelion 25
        - poppy 50
    cost:
        - mana 25
        - poppy 1
        - dandelion 1
    use-cost:
        - dandelion 1
    use-cost-interval: 25
    str-cost: 25 mana, 1 poppy, 1 dandelion, plus 1 flower every so often
    str-cast-self: Flowers grow in your footsteps!
    str-cast-others: Flowers grow in %a's footsteps!
    str-fade: Flowers no longer grow in your footsteps.
```
