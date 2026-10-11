# Description:

An expression is syntax that evaluates to a final value when executed. Some examples of this are:
- Messages with placeholders that are replaced with different values before being used. (e.g. `"%a casted a spell"`, `"Health: %var:meta_current_health:0%"`, etc.)
- [[Variable Modification]] being triggered, where the value is stored back in the same variable.
- [[SlimeSizeSpell]] spell, where the expression evaluated uses the slime's original size to apply the evaluated value to its size.



---
# Placeholders:

Here's a list of MS placeholders:
- For documentation, required parameters are in `<>`, optional are in `[]`.
- PAPI placeholders can be resolved by non-player entities - the expansion does its own logic for such cases.
- Variable placeholders do not work for non-player entities unless the variable is of a global type.
- You cannot put MS placeholders inside each other (e.g. `%var:%arg:1:0%:0%`). One must end before another is specified. You can however put PAPI's inner placeholders inside each other (e.g. `%a_{b_{c}}%`). [MS has a PAPI Expansion](https://github.com/JasperLorelai/Expansion-MagicSpells) with which you can do something like: `str-cast-self: %papi:ms_cooldown_now_{ms_selectedspell},0% seconds left`

| Format | Description |
|--------|-------------|
| `%var:<varName>:[precision]%` | Return the recipient's variable value. `precision` defines decimal places. |
| `%castervar:<varName>:[precision]%` | Same as above, but the recipient is always the caster. |
| `%targetvar:<varName>:[precision]%` | Same as above, but the recipient is always the target player. |
| `%locationvar:<varName>:[precision]%` | Return the variable value at the targeted location (or caster's location if no target). |
| `%casterlocationvar:<varName>:[precision]%` | Return the variable value at the caster's block location. |
| `%targetlocationvar:<varName>:[precision]%` | Return the variable value at the target's block location. |
| `%playervar:<player>:<varName>:[precision]%` | `player` can be the username of a player. |
| `%arg:<index>:<default>%` | Returns the spell's cast argument value. `index` starts at 1. Spell arguments are passed from subspell to subspell, created either with the cast command (e.g. `/c spellName arg1 arg2 ...`) or (**since Beta 13**) with the [`args` sub-spell cast argument](Cast-arguments#args). On the cast command, wrap an argument in `"..."` or `'...'` so spaces inside it are not treated as separators (see [[Commands#spell-arguments-spellargs]]). |
| `%papi:<placeholder>%` | **Since Beta 13.** Return the placeholder's value parsed against the recipient. Supports inner PAPI placeholders with `{}` (e.g. `%papi:animations_<appear>{player_name}</appear>%`). |
| `%casterpapi:<placeholder>%` | **Since Beta 13.** Same as above, but the recipient is always the caster. |
| `%targetpapi:<placeholder>%` | **Since Beta 13.** Same as above, but the recipient is always the target. |
| `%playerpapi:<player>:<placeholder>%` | `player` can be the username of a player. |
| `%cast_item%` | Magic-item internal name of the item that initiated the cast (`SpellData.castItem`), from the stack's `magicitem` PDC. Empty / unresolved when the cast was not started from an item. Usable in string ConfigData (including magic-item options that resolve via `%cast_item%`). |



---
# String:

String expressions support [placeholder](#placeholders) text replacement. Additional placeholders used in string expressions are `%a` for the caster's name, `%t` for the target's, and `%cast_item%` for the casting magic-item name (when present).



---
# Rich Text:

* Rich Text extends [string expressions](#string) by adding the [MiniMessage](https://docs.advntr.dev/minimessage/format.html) format with which you can add colors to your text (hex too), hover text, click actions, and some other features.
* You can also color text with legacy color codes [Minecraft uses](https://minecraft.wiki/w/Formatting_codes#Usage), or Spigot's where the code starts with `&` instead of `§`. You can specify legacy hex colors (e.g. `#c0ffee`) by using `&x&c&0&f&f&e&e` or `&#c0ffee`.
* An example of Rich Text is: `str-cast-self: "<aqua>Health<white>: <red>%var:meta_current_health:0%<black>/</black>%var:meta_current_health:0%</red>"`

![Rich Text](https://cdn.discordapp.com/attachments/1079904377571131433/1167789417193291829/image.png?ex=654f67a5&is=653cf2a5&hm=557fdade3d62509d892b801ef8d174a926fe51511f199d26068a10ea2b6bae75 "Rich Text")



---
# Function:

> [!WARNING]
> This is only possible **since Beta 13**. It has to be an unchanging "constant" value in older versions.

Function expression evaluates into one numeric output. They support [placeholder](#placeholders) value replacement. Note: we use [exp4j](https://www.objecthunter.net/exp4j/) for this.
An additional `power` [placeholder](#placeholders) is possible to use in these expressions, which refers to spell power (e.g. `damage: "4 * power"`).


## Operators:

| Name | Example |
|------|---------|
| Addition | `2 + 2` |
| Subtraction | `2 - 2` |
| Multiplication | `2 * 2` |
| Division | `2 / 2` |
| Exponents | `2 ^ 2` |
| Unary Minus & Plus (Sign Operators) | `+2 - (-2)` |
| Modulo (remainder of division) | `2 % 2` |


## Math Functions:

| Name | Function |
|------|----------|
| Absolute value | `abs` |
| Arc cosine | `acos` |
| Arc sine | `asin` |
| Arc tangent | `atan` |
| Cubic root | `cbrt` |
| Nearest upper integer | `ceil` |
| Cosine | `cos` |
| Hyperbolic cosine | `cosh` |
| Euler's number raised to the power (e^x) | `exp` |
| Nearest lower integer | `floor` |
| Logarithmus naturalis (base e) | `log` |
| Logarithm (base 10) | `log10` |
| Logarithm (base 2) | `log2` |
| Sine | `sin` |
| Hyperbolic sine | `sinh` |
| Square root | `sqrt` |
| Tangent | `tan` |
| Hyperbolic tangent | `tanh` |
| Signum function | `signum` |


## Extra Functions:

| Function | Description |
|----------|-------------|
| `rand(x,y)` | Generate a random number from x to y. |
| `prob(p,x,y)` | A random (p%) chance to return x, else return y. |
| `min(x,y)` | Return the minimum of x or y. |
| `max(x,y)` | Return the maximum of x or y. |
| `select(v,x,y,z)` | If `v < 0`, return x, if `v = 0` return y, if `v > 0` return z. |



---
# Testing:

If it isn't clear if an option has support for expressions instead of constant values, use a placeholder or a function with a predictable value that differs from its default value (e.g. `1+1` for functions, `"%arg:10:x%"` for strings - default value `x` is used since 10th arg wasn't supplied).
