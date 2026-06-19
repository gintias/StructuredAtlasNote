# Theory Atlas Union Parse Report

## Coverage

- Source lines: **2553**
- Nonblank source lines: **1793**
- Parsed records: **437**
- Parsed nonblank lines: **1793/1793**
- Unparsed nonblank lines: **0**

## Record counts

- `admonition_callout`: **22**
- `diagram_mermaid`: **40**
- `display_math_block`: **2**
- `engine_callout`: **23**
- `frontmatter`: **1**
- `hands_up_handoff`: **37**
- `horizontal_rule`: **47**
- `list_block`: **1**
- `map_heading`: **1**
- `object_entry`: **145**
- `part_heading`: **3**
- `prose_paragraph`: **13**
- `room_heading`: **43**
- `room_orientation`: **46**
- `synthesis_label`: **9**
- `table_block`: **3**
- `title_heading`: **1**

## Shape-overlap checks after full union parse

- object metadata rows (needs/yields/links): **0**
- engine markers: **0**
- mermaid fences: **0**
- callout markers: **0**
- hands-up markers: **0**
- bold-dot lines: **0**
- display math fences: **0**
- table rows: **0**

## Interpretation

The union parser classified every nonblank line into a declared block type. This is a complete structural parse at the Markdown-shape level, not a mathematical proof that every field is semantically perfect.

## Suggested content-type schema

```text
frontmatter | title_heading | part_heading | room_heading | map_heading | section_heading | horizontal_rule | room_orientation | object_entry | engine_callout | admonition_callout | diagram_mermaid | hands_up_handoff | table_block | display_math_block | synthesis_label | list_block | code_fence | prose_paragraph
```