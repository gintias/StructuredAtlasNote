from pathlib import Path

from theory_atlas.parser import parse_file
from theory_atlas.renderer import render


def test_current_atlas_exact_roundtrip():
    path = Path("atlases/algebraic-syntax-fol/atlas.md")
    text = path.read_text(encoding="utf-8")
    ast = parse_file(path)
    assert render(ast) == text


def test_current_atlas_primary_counts_are_reasonable():
    ast = parse_file("atlases/algebraic-syntax-fol/atlas.md")
    counts = {}
    for block in ast.blocks:
        counts[block.type] = counts.get(block.type, 0) + 1
    assert counts.get("object_entry", 0) >= 140
    assert counts.get("engine_callout", 0) >= 20
    assert counts.get("diagram_mermaid", 0) >= 35
