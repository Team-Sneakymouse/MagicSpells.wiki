# Custom Recipes

Custom recipes can be defined in the `general.yml` file or any spell file. The main configuration looks like this:
```yml
recipes:
   randomKey:
       # (Recipe configuration section)
       # type: 
```

### General configuration
| Option | Description |
|---|---|
| `type` | Valid types: [`shaped`](#shaped-recipe), [`shapeless`](#shapeless-recipe), and [`furnace`](#cooking-recipe).<br>1.14+: [`smoking`](#cooking-recipe), [`campfire`](#cooking-recipe), [`blasting`](#cooking-recipe), [`stonecutting`](#stonecutter-recipe), and [`smithing`](#smithing-recipe). |
| `result` | Magic Item |
| `quantity` | Quantity of the result. |
| `group` | A string. This can be used to group recipes in the Recipe Book. For example, all dye recipes are grouped. Ignored for `stonecutting` (Paper no longer uses recipe groups for that type). |
| `namespace-key` | This key is a string which makes the recipe unique from all other recipes. It has to be lowercase. |

#### Shaped Recipe:
| Option | Description |
|---|---|
| `shape` | Recipe shape is a string list. Should have 3 string elements, every 3 characters long. It's representing a 3x3 shape. Check below for an example. |
| `ingredients ` | Map of the ingredients. Key-value pair, where the key is a shape character, and value is a material. Unmapped characters usually represent air. |

**Example:**
```yml
shape:
    - "I#I"
    - "III"
    - "III"
ingredients:
    I: iron_ingot
```

#### Shapeless Recipe:
| Option | Description |
|---|---|
| `ingredients` | A string list of materials. |

#### Cooking Recipe:
This represents `smoking`, `campfire` and `blasting` recipes.

| Option | Description |
|---|---|
| `ingredient` | A material. |
| `experience` | Number of experience score to reward. |
| `cooking-time` | Server ticks duration. |

#### Stonecutter Recipe:
| Option | Description |
|---|---|
| `ingredient` | A material. |

#### Smithing Recipe:
Registered as a `SmithingTransformRecipe` (1.20+). Without a template, any item (including empty) is accepted in the template slot.

| Option | Description |
|---|---|
| `base` | A material. |
| `addition` | A material. |
| `template` | Optional material for the smithing template slot. Omit or leave empty for no template requirement. |