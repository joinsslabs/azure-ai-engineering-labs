# Document Intelligence Ingestion: Implementation Steps

## Step 1: Convert a document
```bash
python 05-document-intelligence-ingestion/code/extract.py ~/sample.pdf out/converted
```

## Step 2: Compare it with the original
Open the Markdown file. Check three things: are headings marked with `#`, did the table keep its rows and columns, and are page headers repeated in the text?

## Step 3: Ingest the sample policies
```bash
python -m azure_ai_labs.ingest data/policies
```

## Step 4: Run it again
The chunk count should be the same and nothing should be duplicated.

## Step 5: Withdraw a rule
Delete the "Travel class" section from `data/policies/expenses.md` and ingest again. Expect one stale chunk to be removed. Then restore the file and ingest once more:
```bash
git checkout data/policies/expenses.md
python -m azure_ai_labs.ingest data/policies
```
