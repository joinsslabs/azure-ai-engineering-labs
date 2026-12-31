# Azure AI Search: Hybrid Retrieval: Implementation Steps

## Step 1: Compare the modes
```bash
python 06-azure-ai-search-hybrid-retrieval/code/compare_modes.py
```
The script reports hit@1: how often the first result comes from the right document.

## Step 2: Study the misses
For each missed question, look for the words it shares with the right document. "Is MFA optional" and "Multifactor authentication is mandatory" are a good example.

## Step 3: Change the depth
Set `TOP = 3` and run again. The modes should move closer together. With four small documents, most modes do well at depth 3, so do not read this as proof for a large corpus.

## Step 4: Add your own questions
Add three questions to `data/eval/golden.jsonl` phrased the way a colleague would ask them, then run again.

## Step 5: Look at the semantic ranker plan
```bash
az search service show -g rg-ai-labs -n <search-name> --query semanticSearch
```
The template uses the free plan, which has a monthly query allowance.
