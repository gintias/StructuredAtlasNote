# Project Brief — Theory Atlas Block Grammar

This project was distilled from a ChatGPT session exploring a large Obsidian Markdown note called **Theory Atlas — Algebraic Syntax into First-Order Logic**.

## What was discovered

The note is not arbitrary Markdown. It is a typed document system rendered as Markdown. The surface file is an ordered union of a small set of block shapes:

- frontmatter
- title heading
- part heading
- room heading
- map/section heading
- room orientation
- object entry
- engine callout
- admonition callout
- Mermaid diagram
- hands-up handoff
- synthesis label
- table block
- display math block
- list block
- prose paragraph
- horizontal rule
- blank lines

A union parse of the current atlas classified every nonblank line into one of these shapes.

## Important prior repair

The source originally used Markdown code spans for math-like notation, for example `` `\mathrm{Expr}` `` and `` `Σ_L` ``. These were renderer-normalized into math spans such as `$\mathrm{Expr}$` and `$Σ_L$`. A Mermaid typo `-. .->` was also normalized to `-.->`.

The current `atlases/algebraic-syntax-fol/atlas.md` should be treated as the renderer-normalized ground truth.

## Working claim

For a compliant atlas document, the Markdown and AST determine each other modulo the parser/renderer:

```text
parse(markdown) = ast
render(ast) = markdown
```

This repo is organized to make that claim testable by roundtrip checks.

## Near-term goals for Codex

1. Harden the parser beyond the starter heuristic.
2. Make `object_entry` and `engine_callout` field extraction stricter.
3. Add schema validation and useful diagnostics.
4. Keep exact roundtrip rendering.
5. Add tests for every block type.
6. Support adding new Theory Atlas instances under `atlases/`.
