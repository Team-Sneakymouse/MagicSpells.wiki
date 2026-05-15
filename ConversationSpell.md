[Source Code](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/core/src/main/java/com/nisovin/magicspells/spells/targeted/ConversationSpell.java)

```yml
spell-class: ".targeted.ConversationSpell"
```

# Description:

Opens a chat prompt that can be used to store the target's response in a variable.

# Configuration:

| Option | Description |
|--------|-------------|
| `conversation` | Starts a section with a number of options. Will fail if not defined. |

## Conversation Options:

| Option | Description | Data Type |
|--------|-------------|-----------|
| `prefix` | Accepts a string (**in quotes**), must be within the conversation section. | String |
| `local-echo` | Whether or not to let the player see their responses in chat. | Boolean (True/False) |
| `timeout-seconds` | The amount of time until the conversation automatically closes. | Int |
| `escape-sequence` | The string (**in quotes**) the player can send to exit the conversation spell. | String |
| `first-prompt` | Starts a section with a number of options. Will fail if not defined. | [Prompt Options](#prompt-options) |

## Prompt Options:

| Option | Description |
|--------|-------------|
| `prompt-type` | Accepts the values regex, fixed-set, or enum. More info [here](https://github.com/Team-Sneakymouse/MagicSpells/blob/DvZ/MagicSpells%20Config%20Objects.md#conversationfactory). |
| `prompt-text` | Accepts a string. The message that will be sent to the player upon the spell being cast. |
| `variable-name` | The variable to save the response to. |
| `spell-on-end` | The subspell to cast when the conversation is answered. |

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
