# RAG Application with Citations: Implementation Steps

## Step 1: Ask a question
```bash
python 07-rag-application-with-citations/code/ask.py "Can I carry leave over to next year?"
```

## Step 2: Ask something the policies do not cover
```bash
python 07-rag-application-with-citations/code/ask.py "Which dental insurance do we have?"
```

## Step 3: Ask for a combination
```bash
python 07-rag-application-with-citations/code/ask.py "I want to work from Spain for a month. What do I need to do, and by when should I ask?"
```
The policy says 20 working days and advance approval, but gives no deadline. See whether the answer admits that.

## Step 4: Read the pipeline
Open `src/azure_ai_labs/rag.py` and follow one question through `ask`.

## Step 5: Run it as an API
```bash
uvicorn azure_ai_labs.api:create_app --factory --port 8000
```
In a second terminal:
```bash
curl -s http://localhost:8000/ask -H 'Content-Type: application/json' \
  -d '{"question": "How fast do I report a stolen laptop?"}'
```

## Step 6: Run the tests
```bash
pytest -k "citation or api or passages"
```
