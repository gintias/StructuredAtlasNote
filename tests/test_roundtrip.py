from pathlib import Path

from theory_atlas.parser import parse_file
from theory_atlas.renderer import render


def test_mini_fixture_exact_roundtrip():
    path = Path("tests/fixtures/mini_atlas.md")
    text = path.read_text(encoding="utf-8")
    ast = parse_file(path)
    assert render(ast) == text


def test_mini_fixture_has_primary_blocks():
    ast = parse_file("tests/fixtures/mini_atlas.md")
    types = [block.type for block in ast.blocks]
    assert "object_entry" in types
    assert "engine_callout" in types
    assert "diagram_mermaid" in types
    assert "hands_up_handoff" in types
