**Description:** Play an animation on the player's screen using a resource pack font and a rapidly updating Title effect.

[Source Code](https://github.com/MomoPewpew/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spelleffects/effecttypes/FontAnimation.java)

### Configuration:
| Option | Description | Variable Type | Default Value |
|---|---|---|---|
| `type` | A material to drop. | String | "" |
| `amount` | Defines the number of items to drop. | Integer | 15 |
| `duration` | Defines the lifetime of the dropped items. | Integer | 10 |
| `force` | Defines the spread of the dropped items. | Double | 1 |

### Example:
```yaml
#Simple animation snippet
danger:
    spell-class: ".instant.DummySpell"
    effects:
        fontanimation:
            position: caster
            effect: fontanimation
            name: "dvz:danger_subtitle"
            duration: 37
```

```yaml
#A demonstration of how to loop an animation
demonstration-fontanimation-loop:
    spell-class: ".instant.DummySpell"
    effects:
        fontanimation:
            position: caster
            effect: fontanimation
            name: "dvz:danger_subtitle"
            duration: 185
            floor-frame: 0
            ceiling-frame: 36
```

```yaml
#A demonstration of how to start and end an animation at custom points
demonstration-fontanimation-customstart:
    spell-class: ".instant.DummySpell"
    effects:
        fontanimation:
            position: caster
            effect: fontanimation
            name: "dvz:danger_subtitle"
            duration: 37
            start-frame: 16
            floor-frame: 0
            ceiling-frame: 36
            fade-out: true
```

```yaml
#A demonstration of an animation that loops so long as a buff is active. Also it's coloured magenta by using the prefix &d
danger-buff:
    spell-class: ".buff.DummySpell"
    toggle: true
    duration: 0
    effects:
        fontanimation:
            position: buff
            effect-interval: 37
            effect: fontanimation
            name: "dvz:danger_subtitle"
            duration: 37
            prefix: "&d"
```

```yaml
#Using the "square" font which is a grey square with 50% transparency, to make a magenta overlay
overlay-magenta:
    spell-class: ".buff.DummySpell"
    toggle: true
    duration: 0
    effects:
        fontanimation:
            position: buff
            effect-interval: 1
            effect: fontanimation
            name: "dvz:square_title"
            title-part: title
            interval: 1
            fade-out: true
            duration: 1
            prefix: "&d"
```

```yaml
##Black bars
black_bars:
    spell-class: ".MultiSpell"
    modifiers:
        - buffactive black_bars-loop castinstead black_bars-loop
    spells:
        - DELAY 20
        - black_bars-loop
    effects:
        fontanimation:
            position: caster
            effect: fontanimation
            name: "dvz:black_bars_title"
            title-part: title
            duration: 20

black_bars-loop:
    spell-class: ".buff.DummySpell"
    helper-spell: true
    toggle: true
    duration: 0
    spell-on-end: black_bars-hide
    effects:
        fontanimation:
            position: buff
            effect-interval: 1
            effect: fontanimation
            name: "dvz:black_bars_title"
            title-part: title
            start-frame: 19
            interval: 1
            fade-out: true
            duration: 1

black_bars-hide:
    spell-class: ".instant.DummySpell"
    helper-spell: true
    effects:
        fontanimation:
            position: caster
            effect: fontanimation
            name: "dvz:black_bars_title"
            title-part: title
            duration: 20
            ceiling-frame: 19
            reverse: true
```

```yaml
##Variable replacement example
test-miningBar:
    spell-class: ".instant.DummySpell"
    effects:
        fontanimation:
            position: caster
            effect: fontanimation
            name: "lom:levelbars_mining_%var:animation_height:0%"
            start-frame: 24
            interval: 1
            duration: 20
            fade-in: 40
            fade-out: 40
```