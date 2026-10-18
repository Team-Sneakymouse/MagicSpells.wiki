[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/BombSpell.java)

```yml
spell-class: ".targeted.BombSpell"
```

# Description
Targeted spell. Spawns a block which disappears after a delay, casting a spell at its location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `block` | [Material](https://jd.papermc.io/paper/1.20/org/bukkit/Material.html) of the block. | `stone` | no |
| `fuse` | Delay in ticks before the block disappears. | `100` | yes |
| `interval` | Interval in ticks between playing effects. | `20` | yes |
| `spell` | [Sub-spell](Spell-chaining#sub-spells) to cast after the block disappears. | `""` | no |

# Example:

```yml
Smoke-Bomb:
    spell-class: ".targeted.BombSpell"
    name: "Smoke Bomb"
    cast-item: bone
    permission-name: smoke_bomb
    block: cyan_terracotta
    fuse: 60
    interval: 5
    spell: MULTI_SMOKE_BOMB
    effects:
        eff1:
            position: special
            effect: particles
            height-offset: 0.5
            particle-name: SMOKE_NORMAL
            horiz-spread: 0.5
            vert-spread: 0.5
            speed: 0.04
            count: 25
        eff2:
            position: delayed
            effect: particles
            height-offset: 1
            particle-name: redstone
            horiz-spread: 1
            vert-spread: 1
            color: FF0000
            speed: 0.04
            count: 50
MULTI_SMOKE_BOMB:
    spell-class: ".TargetedMultiSpell"
    helper-spell: true
    permission-name: smoke_bomb
    require-entity-target: false
    stop-on-fail: false
    spells:
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
        - DELAY 2
        - EFF_SMOKE_BOMB
EFF_SMOKE_BOMB:
    spell-class: ".targeted.DummySpell"
    helper-spell: true
    permission-name: smoke_bomb
    effects:
        eff1:
            position: target
            effect: particles
            height-offset: 2
            particle-name: REDSTONE
            horiz-spread: 2
            vert-spread: 2
            color: 000000
            speed: 0.04
            count: 75
```
