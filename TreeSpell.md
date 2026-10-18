[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/TreeSpell.java)

```yml
spell-class: ".targeted.TreeSpell"
```

# Description
A targeted spell that makes a tree grow at the targeted location.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|---|---|---|---|
| `tree-type` | [Type of the tree](https://hub.spigotmc.org/javadocs/spigot/org/bukkit/TreeType.html). | tree | no |
| `animation-speed` | Speed of the tree grow animation. | 20 | yes |

Tree types include: tree, big_tree, redwood, tall_redwood, birch, jungle, small_jungle, cocoa_tree, jungle_bush, red_mushroom, brown_mushroom, swamp, acacia, dark_oak, mega_redwood, tall_birch, chorus_plant.

# Example:

```yaml
growtree:
    spell-class: ".targeted.TreeSpell"
    tree-type: redwood
```
