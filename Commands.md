[(Source code)](https://github.com/Team-Sneakymouse/MagicSpells/blob/main/core/src/main/java/com/nisovin/magicspells/commands/MagicCommand.java)

* __**<> required parameter**__
* __**[] optional parameter**__

## Command List:

#### /ms help \[command\]
- **Description:** Displays command help or the list of existing commands.
- **Permission:** `magicspells.command.help`
- **Granted by default to:** Everyone

#### /ms reload \[player\]
- **Description:** Reloads MagicSpells. If player is specified, then it reloads their spellbook.
- **Permission:** `magicspells.command.reload` & `magicspells.command.reload.spellbook`
- **Granted by default to:** OPs

#### /ms reloadeffectlib
- **Description:** Reloads EffectLib, the shaded version inside MagicSpells.
- **Permission:** `magicspells.command.reload.effectlib`
- **Granted by default to:** OPs

#### /ms taskinfo
- **Description:** Displays information about how many MagicSpells and EffectLib Bukkit tasks are active. This is helpful for monitoring performance.
- **Permission:** `magicspells.command.taskinfo`
- **Granted by default to:** OPs

#### /ms resetcd \[player\] \[spell\]
- **Description:** Reset cooldown
    * `player`  can be `*` to refer to all online players.
    * `spell`  can be `*` to refer to all spells.
- **Permission:** `magicspells.command.resetcd`
- **Granted by default to:** OPs

#### /ms mana show
- **Description:** Display your mana.
- **Permission:** `magicspells.command.mana.show`
- **Granted by default to:** OPs
- **Aliases:** `/mana`

#### /ms mana reset \[player\]
- **Description:** Reset mana of yourself or another player.
- **Permission:** `magicspells.command.mana.reset`
- **Granted by default to:** OPs

#### /ms mana setmax \[player\] \<amount\>
- **Description:** Set the max mana of yourself or another player.
- **Permission:** `magicspells.command.mana.setmax`
- **Granted by default to:** OPs

#### /ms mana add \[player\] \<amount\>
- **Description:** Add mana to yourself or another player.
- **Permission:** `magicspells.command.mana.add`
- **Granted by default to:** OPs

#### /ms mana set \[player\] \<amount\>
- **Description:** Set your or another player's mana to a new value.
- **Permission:** `magicspells.command.mana.set`
- **Granted by default to:** OPs

#### /ms mana updaterank \[player\]
- **Description:** Update your or another player's mana rank.
- **Permission:** `magicspells.command.mana.updaterank`
- **Granted by default to:** OPs

#### /ms variable show \<variable\> \[player\]
- **Description:** Display value of a variable.
- **Permission:** `magicspells.command.variable.show`
- **Granted by default to:** OPs

#### /ms variable modify \<variable\> \<player\> \<varMod\>
- **Description:** Modify a variable's value.
- **Permission:** `magicspells.command.variable.modify`
- **Granted by default to:** OPs

#### /ms magicitem \<magicItem\> \[amount\] \[player\]
- **Description:** Give a user a Magic Item.
- **Permission:** `magicspells.command.magicitem`
- **Granted by default to:** OPs

#### /ms util download \<url\> \<fileName\>
- **Description:** Download a file from the specified URL and save it with the specified name. (The spell file prefix is not automatically added.)
- **Permission:** `magicspells.command.util.download`
- **Granted by default to:** OPs

#### /ms util update \<url\> \<fileName\>
- **Description:** This behaves the same as the download command, except it can overwrite existing files.
- **Permission:** `magicspells.command.util.update`
- **Granted by default to:** OPs

#### /ms util saveskin \[player\]
- **Description:** Save a player's current skin data to a readable file.
- **Permission:** `magicspells.command.util.saveskin`
- **Granted by default to:** OPs

#### /ms util savemagicitems
- **Description:** Save all currently loaded Magic Item internal names, not display names, to `plugins/MagicSpells/magicitem-names.txt`. The UTF-8 file contains one name per line in alphabetical order. Each run replaces the previous export, and no loaded items produces an empty file. Works from players and the console.
- **Permission:** `magicspells.command.util.savemagicitems`
- **Granted by default to:** OPs

#### /ms profilereport
- **Description:** Save profile report to a file.
- **Permission:** `magicspells.command.profilereport`

#### /ms perf start [seconds], /ms perf stop, /ms perf status

- **Description:** Collect bounded spell, subspell, event-handler, and scheduled-task timing with shared inventory-matching counters. Duration defaults to 60 seconds, with a range of 1–300 seconds. JSON reports are written to `plugins/MagicSpells/performance/`.
- Completion messages go to the player or console that started the capture. `stop` acknowledges queueing; `Saved` confirms the completed write. Tab completion offers actions and common capture durations.
- **Permission:** `magicspells.command.profilereport`
- See [[Performance Diagnostics|Performance-Diagnostics]] for measurement boundaries and report interpretation. This capture is independent of the legacy `enable-profiling` setting.
- **Granted by default to:** OPs

#### /ms debug
- **Description:** Toggle MagicSpells debug mode.
- **Permission:** `magicspells.command.debug`
- **Granted by default to:** OPs

#### /ms magicxp
- **Description:** Display your MagicXp.
- **Permission:** `magicspells.command.magicxp`
- **Granted by default to:** OPs
- **Aliases:** `/magicxp`

#### /ms cast self \<spell\> [-p:[power]](#power-parameter) \[spellArgs\]
- **Description:** Cast a spell. (You can optionally define power: -p:1.0)
- **Permissions:**
    * `magicspells.command.cast.self`
    * `magicspells.command.cast.self.helper` - to be able to cast helper spells
- **Granted by default to:** Everyone
- **Aliases:** `/cast` & `/c`

#### /ms cast as \<player/UUID\> \<spell\> [-p:[power]](#power-parameter) \[spellArgs\]
- **Description:** Force a player to cast a spell. (You can optionally define power: -p:1.0)
- **Permission:** `magicspells.command.cast.as`
- **Granted by default to:** OPs

#### /ms cast on \<player/UUID\> \<spell\>
- **Description:** Cast a spell on an entity.
- **Permission:** `magicspells.command.cast.on`
- **Granted by default to:** OPs

#### /ms cast at \<spell\> \[world\] \<x\> \<y\> \<z\> \[pitch\] \[yaw\]
- **Description:** Cast a spell at a location.
- **Permission:** `magicspells.command.cast.at`
- **Granted by default to:** OPs

---

### Spell arguments (`spellArgs`)
Extra words after the spell name are passed to the spell as cast arguments (usable via [`%arg`](Expression#placeholders) and similar). Arguments are split on spaces.

Surround an argument in double (`"..."`) or single (`'...'`) quotes to include spaces inside it. The quotes are text qualifiers and are not part of the argument value.

Examples:
- `/c mySpell hello world` → args `hello`, `world`
- `/c mySpell "hello world"` → one arg `hello world`
- `/c mySpell foo "bar baz" qux` → args `foo`, `bar baz`, `qux`

This applies to the cast **command** (`/c`, `/cast`, `/ms cast self`, `/ms cast as`, and the `/c forcecast <player>` alias). Chat incantations still split on spaces only.

### Power parameter:
Access to the power parameter can be toggled using the `magicspells.command.cast.power` permission.
