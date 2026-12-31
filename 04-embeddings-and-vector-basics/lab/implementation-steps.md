# Embeddings and Vector Basics: Implementation Steps

## Step 1: Run the comparison
```bash
python 04-embeddings-and-vector-basics/code/similarity.py
```
The query says "holiday". The best match says "annual leave". They share almost no words.

## Step 2: Inspect the decoy
"Public holiday opening hours" shares a word with the query but not its intent. Note how close its score is.

## Step 3: Find a weakness
Change `QUERY` to `Error E-4471` and add these sentences:
```python
"Error E-4471 means the badge reader is offline.",
"Error E-4417 means the printer is out of paper.",
```
Compare the two scores. Codes that differ by two digits look almost the same to an embedding model.

## Step 4: Try negation
Compare "Alcohol is reimbursed" with "Alcohol is not reimbursed" and record the score.
