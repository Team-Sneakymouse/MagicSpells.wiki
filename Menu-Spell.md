[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/MenuSpell.java)

```yml
spell-class: ".MenuSpell"
```

# Description
A spell that opens a GUI with options.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `title` | The title of the menu. Supports variable replacement. | "Window Title \<spellName\>" | no |
| `delay` | Delay the open event by server ticks. You should set this to at least 1 when chaining menu spells. | 1 | yes |
| `require-entity-target` | If set to true targets entities to cast the spell on. | false | yes |
| `require-location-target` | If set to true targets locations to cast the spell at. | false | yes |
| `target-opens-menu-instead` | If set to true, open the GUI for the targeted entity if `require-entity-target` is true. | false | yes |
| `bypass-normal-cast` | If set to false, all sub-spells in all options will not be cast as a [sub-spell](Spell-chaining#sub-spells), but as a [main spell](Spell-chaining#main-spells). By default, sub-spells are cast in [partial mode](Cast-arguments#mode), ignoring cooldowns and other things listed. Using this spell option ignores all other [cast arguments](Cast-arguments), and it is the equivalent of configuring all sub-spells to be cast in [full mode](Cast-arguments#mode). When false it will check for Reagents/Modifiers/Messages/Cooldowns. | true | yes |
| `filler` | An item to fill slots without items. Uses the [[Cast Items]] format. | null | no |
| `stay-open-non-option` | If set to true, when empty slots or fillers are clicked, the menu will stay open. | true | yes |
| `min-rows` | Minimum number of inventory rows (1–6) when `auto-arrange` is false. Ignored when `auto-arrange` is true (fixed 54-slot inventory). | 1 | no |
| `options` | It's a section with multiple [menu option](#option-configuration) sections. The key can be named whatever. | | no |
| `auto-arrange` | When this is true, the slot config on your options will be ignored and the menu is automatically squished into the smallest space (ignoring options that fail their modifiers). This also adds page buttons if the MenuSpell wants to show more than 50 options. | false | yes |
| `previous-page-item` | The item that is used to display the "Previous Page" button in auto-arrange mode. | green wool "Previous Page" | no |
| `next-page-item` | The item that is used to display the "Next Page" button in auto-arrange mode. | green wool "Next Page" | no |
| `spacer-item` | The item that is shown in slot 51 in auto-arrange mode. Used to add UI elements or other tooltips. | | no |
| `spells-on-drop` | [Sub-spell](Spell-chaining#sub-spells) casted if a specified magic item is dropped on a non-slot, or shift-clicked into the inventory. This is a configuration section with magic item names as keys and spell names as values. | null | yes |

## Option configuration:

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `slot` | The slot to put this item in. If two items have the same slot, the latest will override the previous item. Option modifiers can be used to control this and have a specific item appear based on the condition. Used when `slots` is empty/absent. | | yes |
| `slots` | A list of slots to put the item in. The behaviour is the same as above. If both `slot` and `slots` are defined, `slot` will be ignored. | | yes |
| `item` | Magic item to display. Can be in string format using the [[Cast Items]] format or a configuration section using the [[Magic Items]] format. Custom name and lore support variable replacement. | | yes |
| `items` | List of magic items, using the [[Cast Items]] format, to pick one random item from. If this is defined, it will ignore `item`. | | no |
| `quantity` | Quantity of the specified `item`. This can be a variable name or expression. | 1 | yes |
| `modifiers` | [[Modifiers]] which determine whether the item is displayed in the slot. | | no |
| `spell` | [Sub-spell](Spell-chaining#sub-spells) casted if item is left clicked. | | no |
| `spell-right` | [Sub-spell](Spell-chaining#sub-spells) casted if item is right clicked. | | no |
| `spell-middle` | [Sub-spell](Spell-chaining#sub-spells) casted if item is middle mouse clicked. | | no |
| `spell-sneak-left` | [Sub-spell](Spell-chaining#sub-spells) casted if item is left clicked while sneaking. | | no |
| `spell-sneak-right` | [Sub-spell](Spell-chaining#sub-spells) casted if item is right clicked while sneaking. | | no |
| `spell-drop` | [Sub-spell](Spell-chaining#sub-spells) casted if the item drop hotkey is pressed while hovering over the item. | | no |
| `spell-swap` | [Sub-spell](Spell-chaining#sub-spells) casted if the swap hands hotkey is pressed while hovering over the item. | | no |
| `spells-on-drop` | [Sub-spell](Spell-chaining#sub-spells) casted if a specified magic item is dropped on the item. This is a configuration section with magic item names as keys and spell names as values. | null | yes |
| `power` | The spell power of the clicked spell. | 1 | no |
| `stay-open` | Determines whether the menu should stay open when an item is clicked. The menu is reopened (refreshed) if the item clicked cast a spell which was cast successfully. If it didn't cast successfully, it doesn't close the menu. | false | no |
| `variable-mods-click` | [[Variable-Modification]] A list of variables to be modified on click. These are processed before the spell is cast. | | no |
| `variable-mods-clicked` | [[Variable-Modification]] A list of variables to be modified on click. These are processed after the spell is cast, and require the spell cast to be successful. | | no |

# Examples:

```yaml
Menu:
    spell-class: ".MenuSpell"
    cooldown: 2
    bypass-normal-cast: false
    options: # You can have more than one defined option
        option1: # The name of the option can be anything
            slot: 0 # The first slot starts from 0 to 53
            item: stone
            quantity: 64
            stay-open: false
        option2:
            slot: 1
            item: stone
            quantity: 32
            stay-open: true # Leave the menu open if you select this
```
```yml
CoordsMenu: # A simple example yet a great way to use variable replacement in a MenuSpell
    spell-class: ".MenuSpell"
    cast-item: compass
    title: "&4This GUI shows your coordinates!"
    options:
        coordinates:
            slot: 1
            item: # In this case the item option is a configuration section
              type: compass
              name: "&7&lCoordinates"
              lore:
                - "&9You are now at..."
                - "&cX: &4%var:meta_location_x:0% &cY: &4%var:meta_location_y:0% &cZ: &4%var:meta_location_z:0%"
            stay-open: true
        bedcordinates:
            slot: 7
            item:
              type: bed
              name: "&b&lBed Coordinates"
              lore:
                - "&9You are now at..."
                - "&cX: &4%var:meta_bed_location_x:0% &cY: &4%var:meta_bed_location_y:0% &cZ: &4%var:meta_bed_location_z:0%"
            stay-open: true
```

```yaml
Menu:
    spell-class: ".MenuSpell"
    bypass-normal-cast: false
    options:
        option1:
            slot: 0
            item: stone
            quantity: 64
            stay-open: true
            spell: 1
        option2:
            slot: 1
            item: stone
            quantity: 32
            stay-open: true
            spell: 2
            spells-on-drop:
                item1: test1
                paladin-runeblade: test2
```

```yaml
Menu:
    spell-class: ".MenuSpell"
    bypass-normal-cast: false
    min-rows: 4
    stay-open-non-option: false
    spells-on-drop:
        item2: 3
        paladin-runeblade: 4
    options:
        option1:
            slot: "%var:chance:0%"
            item: stone
            quantity: "%var:chance:0%"
            stay-open: true
            spell: 1
        option2:
            slot: 1
            item: stone
            quantity: "3+1+1"
            stay-open: true
            spell: 2
            spells-on-drop:
                item1: 1
                paladin-runeblade: 2
        option3:
            slot: 5
            item: stone
            quantity: 1
            stay-open: true
            spell: 3
        option4:
            slots:
                - 10
                - 12
            item: dirt
            quantity: 1
            stay-open: true
            spell: 4
```
