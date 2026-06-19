# Codex Bootstrap Prompt

Use this prompt when opening the repo in Codex:

```text
This repo implements a reusable Theory Atlas block grammar system. Please read README.md, PROJECT_BRIEF.md, schema/theory_atlas_schema.md, and atlases/algebraic-syntax-fol/atlas.md first.

Current goal: harden the parser/renderer/validator so that the atlas can be treated as a typed block sequence. Preserve exact roundtrip rendering: parse(markdown) -> AST -> render(AST) must reproduce the original Markdown byte-for-byte except for platform line ending normalization. Existing tests should pass before and after changes.

Near-term tasks:
1. Review src/theory_atlas/parser.py.
2. Strengthen field extraction for object_entry and engine_callout.
3. Add tests for every block type listed in schema/block_types.yaml.
4. Keep generated outputs under atlases/*/generated/ reproducible.
5. Do not rewrite mathematical content while working on parser/schema infrastructure.
```
