from __future__ import annotations

from collections import Counter

from .models import AtlasAST
from .renderer import render


PRIMARY_TYPES = {"object_entry", "engine_callout"}


def audit(ast: AtlasAST, original_text: str | None = None) -> dict:
    counts = Counter(block.type for block in ast.blocks)
    nonblank_source = 0
    if original_text is not None:
        nonblank_source = sum(1 for line in original_text.splitlines() if line.strip())
    nonblank_rendered = sum(1 for line in render(ast).splitlines() if line.strip())
    exact_roundtrip = None if original_text is None else render(ast) == original_text
    return {
        "line_count": ast.line_count,
        "block_count": len(ast.blocks),
        "counts": dict(sorted(counts.items())),
        "nonblank_source_lines": nonblank_source,
        "nonblank_rendered_lines": nonblank_rendered,
        "exact_roundtrip": exact_roundtrip,
    }


def audit_markdown(ast: AtlasAST, original_text: str | None = None) -> str:
    data = audit(ast, original_text)
    lines = ["# Theory Atlas Parse Audit", "", "## Summary", ""]
    for key in ("line_count", "block_count", "nonblank_source_lines", "nonblank_rendered_lines", "exact_roundtrip"):
        lines.append(f"- {key}: **{data[key]}**")
    lines += ["", "## Block counts", ""]
    for key, value in data["counts"].items():
        lines.append(f"- `{key}`: **{value}**")
    return "\n".join(lines) + "\n"
