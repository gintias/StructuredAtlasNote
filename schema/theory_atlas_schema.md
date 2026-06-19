# Theory Atlas Block Grammar v0.1.0

A Theory Atlas document is an ordered sequence of typed blocks rendered as Obsidian-compatible Markdown.

## Invariant

A conforming document should satisfy:

```text
parse(markdown) -> AST
render(AST) -> markdown
```

The renderer is expected to preserve the source exactly when the AST stores each block's raw text.

## Block types

### `frontmatter`

YAML frontmatter bounded by `---` at the beginning of the file.

### `title_heading`

A level-1 Markdown heading that names the atlas.

```md
# Theory Atlas — ...
```

### `part_heading`

A level-1 Markdown heading beginning with `PART`.

```md
# PART I · Universal Algebra and Algebraic Syntax
```

### `room_heading`

A level-2 Markdown heading naming a room.

```md
## I.5 · Free algebras and the universal mapping property
```

### `room_orientation`

An italic paragraph immediately orienting a room.

```md
*The central room of Part I...*
```

### `object_entry`

A reusable mathematical object record.

```md
**$handle$** · Name — essence.

$$
formal datum
$$

**needs** dependencies · **yields** outputs · **links** downstream roles
```

Fields:

```text
handle
name
essence
datum
needs
yields
links
```

### `engine_callout`

A reusable mathematical mechanism/capability.

```md
> **`engine-id`** ⚙ **ENGINE** · Engine name
>
> Description.
>
> $$
> formal claim
> $$
>
> **drives** source movement -> target movement.
> **powered by** reason.
> **enables** later uses.
```

Fields:

```text
handle
name
description
formal_statement
drives
powered_by
enables
```

### `admonition_callout`

An Obsidian callout that is not an engine.

```md
> [!warning] Title
> Content...
```

### `diagram_mermaid`

A Mermaid fenced code block.

```md
```mermaid
flowchart LR
...
```
```

### `hands_up_handoff`

A portable room summary and handoff.

```md
**Hands up.** Summary of what the room exports.
```

### `synthesis_label`

A bold-dot label line that is not a full object entry.

```md
**Free syntax layer** · ...
```

### Other structural blocks

```text
map_heading
section_heading
horizontal_rule
table_block
display_math_block
list_block
code_fence
prose_paragraph
blank_lines
```

## Extension rule

New content must either instantiate an existing block type or first extend this schema with a new block type.
