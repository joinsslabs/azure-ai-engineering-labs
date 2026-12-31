"""Convert a PDF, Office file or image to Markdown with the layout model.

Usage: python 05-document-intelligence-ingestion/code/extract.py <file> <output-folder>
"""

import sys
from pathlib import Path

from azure.ai.documentintelligence.models import DocumentContentFormat

from azure_ai_labs.chunking import chunk_markdown
from azure_ai_labs.clients import document_client
from azure_ai_labs.config import Settings


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    source, folder = Path(sys.argv[1]), Path(sys.argv[2])
    with source.open("rb") as file:
        poller = document_client(Settings.from_env()).begin_analyze_document(
            "prebuilt-layout", body=file, output_content_format=DocumentContentFormat.MARKDOWN
        )
    result = poller.result()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f"{source.stem}.md"
    target.write_text(result.content, encoding="utf-8")
    chunks = chunk_markdown(result.content, target.name)
    print(f"{len(result.pages)} pages, {len(result.tables or [])} tables -> {target}")
    for chunk in chunks[:5]:
        print(f"- [{chunk.heading or 'no heading'}] {chunk.content[:70]!r}")


if __name__ == "__main__":
    main()
