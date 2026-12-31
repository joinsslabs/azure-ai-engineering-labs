# 05 Document Intelligence Ingestion

Company knowledge lives in PDFs, scans and Office files. This module converts them to Markdown with the layout model, splits the result into chunks along headings, and loads the sample policies into a search index.

## Why it matters
Answer quality is mostly decided here. If a table is flattened or a rule is separated from its heading, no prompt will bring the meaning back.

## What you will learn
- How the layout model preserves headings and tables
- Why chunks should follow document structure
- How stable IDs make re-ingestion safe
- Why deleted source text must be removed from the index

## Code
- [`code/extract.py`](code/extract.py): Convert a PDF, Office file or image to Markdown with the layout model.

## Do the lab
Start with [lab/README.md](lab/README.md).

Next: [06 Azure AI Search: Hybrid Retrieval](../06-azure-ai-search-hybrid-retrieval/README.md)
