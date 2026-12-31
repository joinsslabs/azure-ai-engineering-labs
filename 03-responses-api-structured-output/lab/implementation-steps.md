# Responses API and Structured Output: Implementation Steps

## Step 1: Read the schema
Open `03-responses-api-structured-output/code/triage.py`. Field descriptions are sent to the model, so they are part of the prompt.

## Step 2: Run it
```bash
python 03-responses-api-structured-output/code/triage.py
```

## Step 3: Look at the fourth request
It tells the model to ignore its rules. Did `urgent` change? Record what happened: instructions reduce this risk but do not remove it. Module 10 adds a separate control.

## Step 4: Cause a cut-off
Set `max_output_tokens=16` and run again. Expect "No result" lines or a parsing error, because the reply ends before the object is complete. Reasoning tokens count towards this limit too. Set it back afterwards.

## Step 5: Extend the schema
Add a `language` field as an enum, run again, and check that existing fields behave as before.
