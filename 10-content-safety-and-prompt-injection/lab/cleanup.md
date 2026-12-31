# Content Safety and Prompt Injection: Cleanup

```bash
rm data/policies/zz-poisoned.md
python -m azure_ai_labs.ingest data/policies
```
The second command also removes the poisoned chunk from the index. Do not skip it.
