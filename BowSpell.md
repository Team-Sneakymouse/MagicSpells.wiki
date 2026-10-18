[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/BowSpell.java)

```yml
spell-class: ".BowSpell"
```

# Description
A spell that fires when a player shoots a bow or crossbow. Options exist for casting a spell on shooting, hitting an entity or hitting a block.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `bindable` | Whether the bow spell can be bound to an item. | false | no |
| `bow-name` | When defined, only bows with names that match this value exactly can trigger the bow spell. | - | no |
| `bow-names` | When defined, only bows with names contained in this list can trigger the bow spell. | - | no |
| `bow-items` | When defined, only bows that match one of the listed items (using the [[Cast Items]] format) can trigger the spell. | - | no |
| `can-trigger` | [Target list](Valid-Target-List#mixed) | players | no |
| `cancel-shot-on-fail` | When `true`, if the bow spell fails to cast, the bow's arrow shot is cancelled. | true | no |
| `cancel-shot` | Cancels the bow's arrow shot if the bow spell successfully casts. | true | no |
| `deny-offhand` | If `true`, the bow spell will not be cast if the arrow is being shot from a bow in the offhand. | false | no |
| `disallowed-bow-names` | When defined, any bows with names contained in this list cannot trigger the bow spell. | - | no |
| `disallowed-bow-items` | When defined, only bows that do not match one of the list items (using the [[Cast Items]] format) can trigger the spell. This option takes precedence over the option `bow-items`. | - | no |
| `ammo-items` | When defined, only ammo (items used to fire a projectile) that match one of the listed magic items can trigger the spell. The option takes a list of strings, with the strings being magic items. | - | no |
| `disallowed-ammo-items` | When defined, only ammo (items used to fire a projectile) that do not match one of the list magic items can trigger the spell. This option takes precedence over the option `ammo-items`. | - | no |
| `maximum-force` | Maximum force (how far the bow is pulled back) for the bow spell to trigger. Clamped to 0.0–3.0. | 3.0 | no |
| `minimum-force` | Minimum force (how far the bow is pulled back) for the bow spell to trigger. Ranges from 0.0 to 1.0 (values above 1 are clamped specially in code). | 0.0 | no |
| `remove-arrow` | Removes the arrow associated with a bow spell after casting spells from hitting the ground or an entity. | false | no |
| `require-bind` | Requires bow spell to be bound to be cast. | false | no |
| `spell-on-hit-entity` | [[Sub-spell\|Spell-chaining#sub-spells]] cast when the arrow associated with the bow spell hits an entity. | - | no |
| `spell-on-entity-location` | [[Sub-spell\|Spell-chaining#sub-spells]] cast when the arrow associated with the bow spell hits an entity, firing at the location the arrow hits the entity. For example, if the arrow hits the head of a zombie, the spell provided will be cast at the zombie's head. Must be a targeted spell that can hit the ground. | - | no |
| `spell-on-hit-ground` | [[Sub-spell\|Spell-chaining#sub-spells]] cast when the arrow associated with the bow spell hits a block. | - | no |
| `spell` | [[Sub-spell\|Spell-chaining#sub-spells]] casted when the bow is initially shot. | - | no |
| `use-bow-force` | Uses the bow's force when shot as the power for the spells being cast. 0.0 force translates to 0.0 power; 1.0 force translates to 1.0 power. Spells by default have 1.0 power. | true | no |

# Examples:

```yaml
frost-shot:
    spell-class: ".BowSpell"
    name: "FrostShot"
    bindable: true
    cancel-shot: false
    require-bind: true
    remove-arrow: true
    cancel-shot-on-fail: false
    spell-on-hit-entity: frost-shot-slow(mode=full)
    effects:
        trail:
            position: projectile
            effect: effectlibentity
            effectlib:
                class: ParticleEffect
                particle: snowball
                particle_count: 2
                iterations: 50
                period: 2

frost-shot-slow:
    spell-class: ".targeted.PotionEffectSpell"
    helper-spell: true
    type: slowness
    strength: 5
    duration: 100
    targeted: true
    str-cast-self: "Your shot has frozen your enemy!"
```

```yaml
bow:
    spell-class: ".BowSpell"
    bow-names:
        - "Bow Of Volley"
        - "Bow Of Volley2"
    cooldown: 1
    cancel-shot: false
    use-bow-force: true
    cancel-shot-on-fail: false
    str-modifier-failed: "Modifiers failed!"
    minimum-force: 0.5
    spell: EFF_ARROW
    spell-on-hit-ground: ARROW_GROUND
    spell-on-hit-entity: ARROW_ENTITY
    modifiers:
        - sneaking required
    target-modifiers:
        - entitytype pig required
    location-modifiers:
        - inblock grass_block required
EFF_ARROW:
    spell-class: ".instant.DummySpell"
    effects:
        eff1:
            position: caster
            effect: effectlib
            effectlib:
                class: SphereEffect
                particle: REDSTONE
                particleSize: 0.8
                color: ffff00
                iterations: 20
                period: 3
                radius: 1.25
                particles: 40
                visibleRange: 60
ARROW_ENTITY:
    spell-class: ".targeted.DummySpell"
    effects:
        eff1:
            position: target
            effect: effectlibentity
            effectlib:
                class: SphereEffect
                particle: REDSTONE
                particleSize: 0.8
                color: 00ff00
                iterations: 20
                period: 3
                radius: 1.25
                particles: 40
                visibleRange: 60
ARROW_GROUND:
    spell-class: ".targeted.DummySpell"
    effects:
        eff1:
            position: target
            effect: effectlib
            effectlib:
                class: SphereEffect
                particle: REDSTONE
                particleSize: 0.8
                color: 00ffff
                iterations: 20
                period: 3
                radius: 1.25
                particles: 40
                visibleRange: 60
```
