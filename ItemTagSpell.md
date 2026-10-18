[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/instant/ItemTagSpell.java)

```yml
spell-class: ".instant.ItemTagSpell"
```

# Description

Registers attribute matchers that stamp a `magicitem` PDC name onto legacy stacks that predates named magic items. Casting scans the caster's inventories. While at least one ItemTagSpell is loaded, the same tag-then-update pipeline also runs on MagicSpells' shared item listeners (join / character load, inventory open, chunk load, and world item spawns that are not player Q/death drops). Tagging always runs before definition-version checks and attribute rebuilds, so untagged stacks can be named and then updated (see [[Magic Items]] definition versioning).

See [[Magic Items]] and `enable-update-item-data` in [[General Configuration]].

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `mapping` | Section of matchers. Each key is a mapping entry; subsection options are the same shape as a [[Magic Items]] definition, plus optional `internal-name`. | none | no |

## Mapping entry

| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `internal-name` | PDC / items.yml name written when the stack matches. | The mapping key | no |
| *(magic item fields)* | Used only as a match pattern. `amount` and `magicitem` name are ignored when matching. | — | no |

# Example

```yml
tag-legacy-swords:
    spell-class: ".instant.ItemTagSpell"
    mapping:
        old-iron-sword:
            internal-name: iron_sword
            type: iron_sword
            name: "&7Iron Sword"
            lore:
                - "&8A reliable blade."
```
