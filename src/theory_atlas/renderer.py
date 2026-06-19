from __future__ import annotations

from .models import AtlasAST


def render(ast: AtlasAST) -> str:
    """Render an AST back to Markdown by concatenating raw block text."""
    output = "\n".join(block.text for block in ast.blocks)
    if ast.trailing_newline:
        output += "\n"
    return output
