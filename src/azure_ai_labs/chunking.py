"""Split Markdown into chunks that keep their heading path."""

import hashlib
import re
from dataclasses import dataclass

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


@dataclass(frozen=True)
class Chunk:
    id: str
    source: str
    heading: str
    content: str


def _split_long(text: str, max_chars: int) -> list[str]:
    """Pack paragraphs up to max_chars; hard-split any paragraph that is longer."""
    parts: list[str] = []
    current = ""
    for paragraph in re.split(r"\n\s*\n", text):
        paragraph = paragraph.strip()
        while len(paragraph) > max_chars:
            if current:
                parts.append(current)
                current = ""
            cut = paragraph.rfind(" ", 1, max_chars)
            cut = cut if cut > 0 else max_chars
            parts.append(paragraph[:cut].strip())
            paragraph = paragraph[cut:].strip()
        if not paragraph:
            continue
        if current and len(current) + 2 + len(paragraph) > max_chars:
            parts.append(current)
            current = paragraph
        else:
            current = f"{current}\n\n{paragraph}" if current else paragraph
    if current:
        parts.append(current)
    return parts


def chunk_markdown(text: str, source: str, max_chars: int = 1200) -> list[Chunk]:
    sections: list[tuple[str, list[str]]] = [("", [])]
    path: list[tuple[int, str]] = []
    for line in text.splitlines():
        match = HEADING.match(line)
        if match:
            level = len(match.group(1))
            path = [item for item in path if item[0] < level] + [(level, match.group(2))]
            sections.append((" > ".join(title for _, title in path), []))
        else:
            sections[-1][1].append(line)

    chunks: list[Chunk] = []
    for heading, lines in sections:
        for content in _split_long("\n".join(lines), max_chars):
            # A stable id means re-ingesting replaces chunks instead of duplicating them.
            key = f"{source}#{len(chunks)}"
            chunk_id = hashlib.sha256(key.encode()).hexdigest()[:32]
            chunks.append(Chunk(chunk_id, source, heading, content))
    return chunks
