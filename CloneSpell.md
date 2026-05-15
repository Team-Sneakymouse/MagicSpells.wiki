[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/CloneSpell.java)

```yml
spell-class: ".targeted.CloneSpell"
```

# Description:

Produces a fake player at the targeted location that is a clone of the caster.

# Configuration:

| Option | Description | Default value |
|---|---|---|
| `permanent` | If `false`, the RemoveCloneSpell or a plugin reload will be able to remove the clones. | false |
| `clone-equipment` | Whether the casters equipment should be cloned as well. | true|
| `point-blank` | If `true`, the clone will be spawned at the casters location. | true |
| `duration` | Duration in ticks. This only works if `permanent` is false. | 0 |
| `pose` | The name of the [pose](https://hub.spigotmc.org/javadocs/bukkit/org/bukkit/entity/Pose.html) that the clone should take. | "" |


# Examples:

```yaml
death-corpse-sleeping:
    spell-class: ".targeted.CloneSpell"
    helper-spell: true
    pose: "sleeping"
    permanent: true
```