# Azure AI Search: Hybrid Retrieval: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `ResourceNotFound` for the index | Nothing has been ingested | Complete module 05 |
| `403` when searching | Role missing or still being applied | Check roles as in module 02 |
| Semantic query rejected | The semantic ranker is disabled, or its free allowance is used up | Check step 5; use `hybrid` mode meanwhile |
| Every mode scores 1.00 | The questions reuse the documents' own words | Write harder questions |
