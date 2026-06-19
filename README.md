# Theory Atlas

This repository is a Codex-ready project for a reusable **Theory Atlas Block Grammar**.

The immediate instance is:

```text
atlases/algebraic-syntax-fol/atlas.md
```

The goal is to treat a Theory Atlas not as arbitrary Markdown, but as a typed block sequence rendered into Obsidian-compatible Markdown.

## Core idea

```text
Markdown atlas --parse--> AST/block sequence --render--> Markdown atlas
```

The parser should cover every line. Blank lines are represented explicitly as `blank_lines` blocks so exact reconstruction is possible.

## Current status

- The Algebraic Syntax into FOL atlas has been renderer-normalized.
- A union-style parse classified every nonblank line into known block types.
- This repo includes a parser/renderer starter that preserves exact source text by block.
- Generated outputs live under `atlases/*/generated/` and can be regenerated.

## Quickstart

```bash
python -m theory_atlas.cli parse atlases/algebraic-syntax-fol/atlas.md --out atlases/algebraic-syntax-fol/generated/atlas.ast.json
python -m theory_atlas.cli audit atlases/algebraic-syntax-fol/atlas.md --out atlases/algebraic-syntax-fol/generated/atlas.audit.md
python -m theory_atlas.cli roundtrip atlases/algebraic-syntax-fol/atlas.md
```

Or run tests:

```bash
python -m pytest
```

## Canonical files

```text
schema/theory_atlas_schema.md       human-readable block grammar
schema/block_types.yaml             machine-readable block-type summary
atlases/algebraic-syntax-fol/atlas.md  current atlas instance
src/theory_atlas/                   parser, renderer, validator, CLI
```

## Design rule

New content should either instantiate an existing block type or first extend the schema with a new block type.
