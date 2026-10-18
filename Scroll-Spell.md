[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/command/ScrollSpell.java)

```yml
spell-class: ".command.ScrollSpell"
```

# Description
Creates a usable spell scroll from a blank item of `item-id` (default paper). Usage while holding one blank scroll item: `/cast scroll <spell> [uses]`. Clicking a scroll casts the stored spell and decrements uses.

Also supports console creation and optional predefined scrolls by item durability/data id.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `predefined-scrolls` | List of predefined scrolls: `<id> <spellInternalName> [uses]`. | null | no |
| `item-id` | Material used for blank and created scrolls. | paper | no |
| `str-usage` | Usage message when creation args/item are invalid. | `You must hold a single blank paper`<br>`and type /cast scroll <spell> <uses>.` | no |
| `str-on-use` | Message after a successful scroll use. `%s` = spell, `%u` = uses left. | Spell Scroll: %s used. %u uses remaining. | no |
| `str-no-spell` | Message when the spell name is unknown/not known. | You do not know a spell by that name. | no |
| `str-use-fail` | Message when the scroll cannot be used right now. | Unable to use this scroll right now. | no |
| `str-cant-teach` | Message when the caster cannot create a scroll for that spell. | You cannot create a scroll with that spell. | no |
| `str-scroll-name` | Display name of the scroll. `%s` = spell, `%u` = uses. | Magic Scroll: %s | no |
| `str-scroll-subtext` | Lore/subtext on the scroll. `%u` = uses. | Uses remaining: %u | no |
| `str-console-usage` | Console usage error message. | `Invalid arguments defined!`<br>`Valid arguments: <playerName> <spell> <scrollUses>` | no |
| `max-uses` | Maximum uses that can be set when creating a scroll. | 10 | no |
| `default-uses` | Default uses when not specified (also default for predefined scrolls). | 5 | no |
| `cast-for-free` | Whether scroll casts skip the spell's normal reagent cost. | true | no |
| `left-click-cast` | Whether left-click uses the scroll. | false | no |
| `right-click-cast` | Whether right-click uses the scroll. | true | no |
| `ignore-cast-perm` | Whether to ignore the spell's cast permission when using the scroll. | false | no |
| `require-teach-perm` | Whether creating a scroll requires teach permission for that spell. | true | no |
| `bypass-normal-checks` | Whether scroll use bypasses normal spell cast checks. | false | no |
| `remove-scroll-when-depleted` | Whether the item is removed when uses reach zero. | true | no |
| `require-scroll-cast-perm-on-use` | Whether using a scroll requires permission to cast this ScrollSpell. | true | no |
| `charge-reagents-for-spell-per-charge` | Whether creating the scroll charges the spell's reagents per use/charge. | false | no |

# Example:

```yml
scroll:
    spell-class: ".command.ScrollSpell"
    item-id: paper
    default-uses: 5
    right-click-cast: true
```
