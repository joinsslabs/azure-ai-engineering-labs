# Evaluation and Quality Gates: Implementation Steps

## Step 1: Read the dataset
Open `data/eval/golden.jsonl`. Three of the twelve questions have no answer in the policies. Without them, an assistant that always guesses would score well.

## Step 2: Run the evaluation
```bash
python -m azure_ai_labs.evaluation
echo "Exit code: $?"
```

## Step 3: Read the details
```bash
python -m json.tool out/evaluation.json
```
Work from left to right: if `retrieval_hit` is 0, fix retrieval and ignore the answer for now.

## Step 4: Measure the noise
Run it twice more without changing anything. The difference between runs is noise, and any smaller improvement is not evidence.

## Step 5: Break it on purpose
In `src/azure_ai_labs/rag.py`, remove the instruction that starts "If the passages do not contain the answer". Run again and see which metric reacts, if any. Then restore the file:
```bash
git checkout src/azure_ai_labs/rag.py
```

## Step 6: Check the judge
Label the answers in `out/evaluation.json` yourself for groundedness, and count how often you agree with the judge.

## Going further
The `azure-ai-evaluation` package provides ready-made evaluators and can record runs in your Foundry project. Building the metrics once by hand makes it easier to judge what those evaluators are telling you.
