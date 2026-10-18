[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/spells/targeted/ConversationSpell.java)

```yml
spell-class: ".targeted.ConversationSpell"
```

# Description
Opens a chat prompt that can be used to store the target's response in a variable.

> **Shared options:** [[Spell Configuration]]. This page lists only options this type owns.

# Configuration
| Option | Description | Default Value | ConfigData |
|--------|-------------|---------------|------------|
| `conversation` | Section with conversation options. Required. Nested keys are read from this section (not ConfigData). | — | no |

## Conversation Options:

| Option | Description | Default Value | ConfigData |
|--------|-------------|---------------|------------|
| `prefix` | String (**in quotes**) shown as the conversation prefix. | `null` | no |
| `local-echo` | Whether the player sees their responses in chat. | `true` | no |
| `timeout-seconds` | Seconds until the conversation automatically closes. | `30` | no |
| `escape-sequence` | String (**in quotes**) the player can send to exit. | `null` | no |
| `first-prompt` | Section with prompt options. Required. | — | no |

## Prompt Options:

| Option | Description | Default Value | ConfigData |
|--------|-------------|---------------|------------|
| `prompt-type` | `regex`, `fixed-set`, or `enum`. More info [here](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/MagicSpells%20Config%20Objects.md#conversationfactory). | — | no |
| `prompt-text` | Message sent to the player when the prompt starts. | — | no |
| `variable-name` | Variable to save the response to. | — | no |
| `spell-on-end` | [Sub-spell](Spell-chaining#sub-spells) to cast when the conversation is answered. | — | no |

# Example:

```yaml
variables:
    varMagicUserResponse:
        type: playerstring

Conversation:
    spell-class: ".targeted.ConversationSpell"
    target-self: true
    conversation:
        prefix: "§3§l[§bQuest§3§l] §7"
        local-echo: true
        first-prompt:
            prompt-type: fixed-set
            prompt-text: |
                Are you a magic user? Can you help me?
                §3Do you want to accept this quest? §bType your response!
                §7- §aYes
                §7- §cNo
            options:
                - "Yes"
                - "No"
            variable-name: varMagicUserResponse
        timeout-seconds: 6
        escape-sequence: "Exit"
```
```yaml
item-pricegunGold-setprice:
    spell-class: ".targeted.ConversationSpell"
    target-self: true
    conversation:
        prefix: "§6§l[§bPrice Gun§3§l] §7"
        local-echo: true
        first-prompt:
            prompt-type: regex
            regexp: \d+
            prompt-text: |
                What would you like to set the price to?
            variable-name: pricegunGold
        timeout-seconds: 15
        escape: ""
```
