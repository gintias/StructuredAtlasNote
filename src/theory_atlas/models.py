from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Block:
    """A typed Markdown block in a Theory Atlas document."""

    id: str
    type: str
    start_line: int
    end_line: int
    text: str
    fields: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "type": self.type,
            "start_line": self.start_line,
            "end_line": self.end_line,
            "text": self.text,
            **self.fields,
        }


@dataclass
class AtlasAST:
    """A parsed Theory Atlas document."""

    source_path: str | None
    line_count: int
    blocks: list[Block]
    trailing_newline: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "source_path": self.source_path,
            "line_count": self.line_count,
            "block_count": len(self.blocks),
            "trailing_newline": self.trailing_newline,
            "blocks": [block.to_dict() for block in self.blocks],
        }
