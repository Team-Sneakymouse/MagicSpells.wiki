[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/TransmogrifyMenuSpell.java)

```yml
spell-class: ".TransmogrifyMenuSpell"
```

# Description:

Opens a GUI that lets the caster change the `minecraft:item_model` of the **magic item** in their main hand. The first option always reverts to the magic item definition's default `item-model` (or clears `item_model` if the definition has none). Remaining options are admin-defined models. Before applying a model, the spell verifies the item in the original held slot is still the same magic item (ignoring `item_model` differences so re-selection with `stay-open` works).

When a model is applied, the spell writes `item-model` to the stack's `ignored_attributes` PDC so config reloads and the item updater preserve the transmogrified model without requiring `ignored-attributes: item-model` on the magic item definition. Revert removes that entry from the PDC.

Costs to **open** the menu use the normal spell `cost`. Costs to **select** a model use that option's `cost` if defined, otherwise the spell-level `model-cost` fallback.

When there are more than 52 options (revert + models), the menu paginates like [[Player Menu Spell]]: 52 options per page, previous page in slot 52, next page in slot 53.

# Configuration:

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `title` | Inventory title. Supports color codes and variable replacement. | `"Transmogrify <spellName>"` | no |
| `delay` | Delay in server ticks before the menu opens. | `1` | no |
| `min-rows` | Minimum inventory rows when pagination is not needed (1–6). | `1` | no |
| `stay-open` | If true, the menu refreshes and stays open after a successful model change. | `false` | no |
| `filler` | Item used to fill empty slots. Uses the [[Cast Items]] / [[Magic Items]] format. | null | no |
| `previous-page-item` | Item for the previous-page button (slot 52). | green wool "Previous Page" | no |
| `next-page-item` | Item for the next-page button (slot 53). | green wool "Next Page" | no |
| `model-cost` | Fallback cost list (same format as spell `cost`) charged when selecting a model/revert that has no own `cost`. | null | yes |
| `str-not-magic-item` | Message when the caster is not holding a tagged magic item. | `"Hold a magic item in your main hand."` | no |
| `str-item-changed` | Message when the held item changed since the menu opened. | `"Your held item changed — transmogrify cancelled."` | no |
| `revert` | Optional section customizing the built-in first option (see below). | | no |
| `models` | Section of model options. Keys are arbitrary option ids. At least one valid entry is required. | | no |

## Revert section (`revert`):

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `name` | Display name on the revert preview button. | `"&7Default look"` | no |
| `lore` | Optional lore lines on the revert preview. | null | no |
| `cost` | If present, cost for reverting (empty list = free). If omitted, uses `model-cost`. | (use `model-cost`) | yes |

## Model option (`models.<id>`):

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `item-model` | Namespaced key for `minecraft:item_model` (e.g. `magic:staff_ember`). **Required.** | | no |
| `name` | Optional display name override on the preview icon. | (held item name) | no |
| `lore` | Optional lore override on the preview icon. | (held item lore) | no |
| `cost` | If present, cost for this model (empty list = free). If omitted, uses `model-cost`. | (use `model-cost`) | yes |

Shared base options (cooldown, cast-item, mana, messages, effects, etc.) are documented under [[Spell Configuration]].

# Examples:

```yml
test-transmog:
    spell-class: ".TransmogrifyMenuSpell"
    always-granted: true
    incantations: ["/testtransmog"]
    title: "&6Test Transmogrify"
    delay: 1
    min-rows: 1
    stay-open: false
    cost: []
    model-cost: []
    str-not-magic-item: "&cHold the test transmog wand."
    str-item-changed: "&cHeld item changed — cancelled."
    revert:
        name: "&7Default look"
        cost: []
    models:
        blaze:
            item-model: minecraft:blaze_rod
            name: "&6Blaze look"
        torch:
            item-model: minecraft:torch
            name: "&eTorch look"
```
