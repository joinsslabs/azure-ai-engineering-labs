"""Chunk, embed and upload a folder of Markdown files.

Run with: python -m azure_ai_labs.ingest [folder]
"""

import sys
from pathlib import Path

from .chunking import Chunk, chunk_markdown
from .clients import openai_client, search_client, search_index_client
from .config import Settings
from .search_index import build_index


def load_chunks(folder: Path) -> list[Chunk]:
    files = sorted(folder.glob("*.md"))
    if not files:
        raise SystemExit(f"No .md files in {folder}")
    return [c for f in files for c in chunk_markdown(f.read_text(encoding="utf-8"), f.name)]


def embed(client, deployment: str, texts: list[str], batch_size: int = 64) -> list[list[float]]:
    vectors: list[list[float]] = []
    for start in range(0, len(texts), batch_size):
        result = client.embeddings.create(model=deployment, input=texts[start : start + batch_size])
        vectors.extend(item.embedding for item in result.data)
    return vectors


def to_documents(chunks: list[Chunk], vectors: list[list[float]]) -> list[dict]:
    return [
        {
            "id": c.id,
            "source": c.source,
            "heading": c.heading,
            "content": c.content,
            "embedding": v,
        }
        for c, v in zip(chunks, vectors, strict=True)
    ]


def delete_stale(search, current_ids: set[str]) -> int:
    """Remove chunks whose source text no longer exists."""
    existing = {doc["id"] for doc in search.search(search_text="*", select=["id"])}
    stale = sorted(existing - current_ids)
    if stale:
        results = search.delete_documents(documents=[{"id": i} for i in stale])
        failed = [r.key for r in results if not r.succeeded]
        if failed:
            raise RuntimeError(f"{len(failed)} stale chunks could not be deleted: {failed[:5]}")
    return len(stale)


def main() -> None:
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "data/policies")
    settings = Settings.from_env()
    chunks = load_chunks(folder)
    # The heading carries meaning, so embed it together with the text.
    texts = [f"{c.heading}\n{c.content}" for c in chunks]
    vectors = embed(openai_client(settings), settings.embedding_deployment, texts)

    search_index_client(settings).create_or_update_index(build_index(settings.search_index))
    search = search_client(settings)
    results = search.merge_or_upload_documents(documents=to_documents(chunks, vectors))
    failed = [r.key for r in results if not r.succeeded]
    if failed:
        raise SystemExit(f"{len(failed)} chunks failed to upload: {failed[:5]}")
    removed = delete_stale(search, {c.id for c in chunks})
    print(f"Indexed {len(chunks)} chunks into '{settings.search_index}', removed {removed} stale.")


if __name__ == "__main__":
    main()
