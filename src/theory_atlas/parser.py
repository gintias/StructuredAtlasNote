from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from typing import Any

from .models import AtlasAST, Block


OBJECT_HEADER_RE = re.compile(r"^\*\*(?P<handle>.+?)\*\* · (?P<name>.+?)(?: — (?P<essence>.*))?$")
OBJECT_META_RE = re.compile(r"^\*\*needs\*\* (?P<needs>.*?) · \*\*yields\*\* (?P<yields>.*?) · \*\*links\*\* (?P<links>.*)$")
ENGINE_HEADER_RE = re.compile(r"^> \*\*`(?P<handle>[^`]+)`\*\* ⚙ \*\*ENGINE\*\* · (?P<name>.+)$")
CALLOUT_RE = re.compile(r"^> \[!(?P<kind>\w+)\]\s*(?P<title>.*)$")
HEADING_RE = re.compile(r"^(?P<marks>#{1,6})\s+(?P<title>.+)$")


def parse_file(path: str | Path) -> AtlasAST:
    path = Path(path)
    return parse_text(path.read_text(encoding="utf-8"), source_path=str(path))


def parse_text(text: str, source_path: str | None = None) -> AtlasAST:
    # Preserve line boundaries while representing blank separators explicitly.
    lines = text.splitlines()
    blocks: list[Block] = []
    counts: Counter[str] = Counter()

    def add(kind: str, start: int, end: int, **fields: Any) -> None:
        counts[kind] += 1
        block_text = "\n".join(lines[start - 1 : end])
        blocks.append(
            Block(
                id=f"{kind}-{counts[kind]:04d}",
                type=kind,
                start_line=start,
                end_line=end,
                text=block_text,
                fields=fields,
            )
        )

    i = 0
    n = len(lines)

    while i < n:
        s = lines[i]

        # Blank runs are explicit blocks so render(parse(source)) can be exact.
        if s.strip() == "":
            start = i
            while i < n and lines[i].strip() == "":
                i += 1
            add("blank_lines", start + 1, i, count=i - start)
            continue

        # Frontmatter only at beginning.
        if i == 0 and s.strip() == "---":
            j = i + 1
            while j < n and lines[j].strip() != "---":
                j += 1
            if j < n:
                add("frontmatter", i + 1, j + 1)
                i = j + 1
                continue

        # Fenced code blocks, including Mermaid.
        if s.startswith("```"):
            lang = s[3:].strip()
            j = i + 1
            while j < n and not lines[j].startswith("```"):
                j += 1
            end = j + 1 if j < n else n
            add("diagram_mermaid" if lang == "mermaid" else "code_fence", i + 1, end, language=lang)
            i = end
            continue

        # Engine callout.
        if ENGINE_HEADER_RE.match(s):
            start = i
            j = i + 1
            while j < n and (lines[j].startswith(">") or lines[j].strip() == ""):
                if lines[j].strip() == "" and j + 1 < n and not lines[j + 1].startswith(">"):
                    break
                j += 1
            text_block = "\n".join(lines[start:j])
            fields = extract_engine_fields(text_block)
            add("engine_callout", start + 1, j, **fields)
            i = j
            continue

        # Other Obsidian callouts.
        if s.startswith("> [!"):
            start = i
            j = i + 1
            while j < n and (lines[j].startswith(">") or lines[j].strip() == ""):
                if lines[j].strip() == "" and j + 1 < n and not lines[j + 1].startswith(">"):
                    break
                j += 1
            m = CALLOUT_RE.match(s)
            add(
                "admonition_callout",
                start + 1,
                j,
                callout_type=m.group("kind").lower() if m else None,
                title=m.group("title").strip() if m else "",
            )
            i = j
            continue

        # Object entries: bold-dot header followed later by needs/yields/links.
        if OBJECT_HEADER_RE.match(s):
            meta_index = _find_object_meta(lines, i + 1)
            if meta_index is not None:
                end = meta_index + 1
                text_block = "\n".join(lines[i:end])
                fields = extract_object_fields(text_block)
                add("object_entry", i + 1, end, **fields)
                i = end
                continue

        # Headings.
        hm = HEADING_RE.match(s)
        if hm:
            level = len(hm.group("marks"))
            title = hm.group("title").strip()
            if level == 1 and title.startswith("PART "):
                kind = "part_heading"
            elif level == 1:
                kind = "title_heading"
            elif level == 2 and re.match(r"^(?:[IVX]+|I{1,3})\.\d+", title):
                kind = "room_heading"
            elif level == 2 and "map" in title.lower():
                kind = "map_heading"
            else:
                kind = "section_heading"
            add(kind, i + 1, i + 1, level=level, title=title)
            i += 1
            continue

        # Horizontal rule.
        if s.strip() == "---":
            add("horizontal_rule", i + 1, i + 1)
            i += 1
            continue

        # Hands-up handoff.
        if s.startswith("**Hands up.**"):
            add("hands_up_handoff", i + 1, i + 1, summary=s.replace("**Hands up.**", "", 1).strip())
            i += 1
            continue

        # Table block.
        if s.startswith("|") and "|" in s[1:]:
            start = i
            j = i + 1
            while j < n and lines[j].startswith("|"):
                j += 1
            add("table_block", start + 1, j, rows=j - start)
            i = j
            continue

        # Display math block.
        if s.strip() == "$$":
            start = i
            j = i + 1
            while j < n and lines[j].strip() != "$$":
                j += 1
            end = j + 1 if j < n else n
            add("display_math_block", start + 1, end)
            i = end
            continue

        # Room orientation: full-line italic paragraph.
        st = s.strip()
        if st.startswith("*") and st.endswith("*") and not st.startswith("**"):
            add("room_orientation", i + 1, i + 1, content=st.strip("*"))
            i += 1
            continue

        # Synthesis label: bold-dot but not full object entry.
        if re.match(r"^\*\*[^*]+\*\* · ", s):
            add("synthesis_label", i + 1, i + 1)
            i += 1
            continue

        # List block.
        if re.match(r"^\s*(?:[-*+] |\d+\. )", s):
            start = i
            j = i + 1
            while j < n and (lines[j].strip() == "" or re.match(r"^\s*(?:[-*+] |\d+\. )", lines[j]) or lines[j].startswith("  ")):
                if lines[j].strip() == "" and j + 1 < n and not (
                    re.match(r"^\s*(?:[-*+] |\d+\. )", lines[j + 1]) or lines[j + 1].startswith("  ")
                ):
                    break
                j += 1
            add("list_block", start + 1, j)
            i = j
            continue

        # Fallback paragraph: consecutive ordinary nonblank lines.
        start = i
        j = i + 1
        while j < n and lines[j].strip() and not _is_special_start(lines[j]):
            j += 1
        add("prose_paragraph", start + 1, j)
        i = j

    return AtlasAST(source_path=source_path, line_count=n, blocks=blocks, trailing_newline=text.endswith("\n"))


def _looks_like_object_header(line: str) -> bool:
    """Reject obvious synthesis labels while accepting math/prose object handles."""
    if line.startswith("**Hands up.**"):
        return False
    # Object entries in the current atlas have math handles or code-ish handles.
    head = line.split("** · ", 1)[0]
    return "$" in head or "`" in head or " vs " in line


def _find_object_meta(lines: list[str], start: int, max_scan: int = 32) -> int | None:
    """Find the needs/yields/links row belonging to an object header.

    Object bodies may contain display math and ordinary prose before the metadata row.
    They should not cross into the next block type.
    """
    for k in range(start, min(len(lines), start + max_scan)):
        line = lines[k]
        if OBJECT_META_RE.match(line):
            return k
        if line.strip() == "" or line.strip() == "$$":
            continue
        if k > start and (
            line.startswith("#")
            or line.startswith(">")
            or line.startswith("```")
            or line.startswith("**Hands up.**")
            or line.startswith("|")
            or re.match(r"^\*\*[^*]+\*\* · ", line)
            or re.match(r"^\s*(?:[-*+] |\d+\. )", line)
        ):
            return None
    return None


def _is_special_start(line: str) -> bool:
    s = line.strip()
    return (
        s == ""
        or line.startswith("#")
        or s == "---"
        or line.startswith("> [!")
        or ENGINE_HEADER_RE.match(line) is not None
        or line.startswith("```")
        or line.startswith("**Hands up.**")
        or line.startswith("|")
        or s == "$$"
        or (s.startswith("*") and s.endswith("*") and not s.startswith("**"))
        or re.match(r"^\*\*[^*]+\*\* · ", line) is not None
        or re.match(r"^\s*(?:[-*+] |\d+\. )", line) is not None
    )


def extract_object_fields(text_block: str) -> dict[str, Any]:
    lines = text_block.splitlines()
    header = OBJECT_HEADER_RE.match(lines[0])
    meta = None
    for line in lines:
        meta = OBJECT_META_RE.match(line)
        if meta:
            break
    datum = _extract_first_display_math(text_block)
    return {
        "handle": header.group("handle") if header else None,
        "name": header.group("name").strip() if header else None,
        "essence": (header.group("essence") or "").strip() if header else None,
        "datum": datum,
        "needs": meta.group("needs").strip() if meta else None,
        "yields": meta.group("yields").strip() if meta else None,
        "links": meta.group("links").strip() if meta else None,
    }


def extract_engine_fields(text_block: str) -> dict[str, Any]:
    lines = text_block.splitlines()
    header = ENGINE_HEADER_RE.match(lines[0])
    plain = [line[2:] if line.startswith("> ") else (line[1:] if line.startswith(">") else line) for line in lines]
    body = "\n".join(plain)
    fields: dict[str, Any] = {
        "handle": header.group("handle") if header else None,
        "name": header.group("name").strip() if header else None,
        "formal_statement": _extract_first_display_math(body),
    }
    for label in ("drives", "powered by", "enables"):
        m = re.search(rf"\*\*{re.escape(label)}\*\*\s*(.*)", body)
        fields[label.replace(" ", "_")] = m.group(1).strip() if m else None
    description_lines = []
    for line in plain[1:]:
        if line.strip() in {"", "$$"} or line.lstrip().startswith("**drives**"):
            continue
        if "**powered by**" in line or "**enables**" in line:
            continue
        if line.startswith("$") or line.startswith("\\"):
            continue
        if line.strip().startswith("**"):
            continue
        description_lines.append(line.strip())
    fields["description"] = " ".join(x for x in description_lines if x)
    return fields


def _extract_first_display_math(text: str) -> str | None:
    m = re.search(r"\$\$\n(?P<body>.*?)\n\$\$", text, flags=re.S)
    return m.group("body").strip() if m else None
