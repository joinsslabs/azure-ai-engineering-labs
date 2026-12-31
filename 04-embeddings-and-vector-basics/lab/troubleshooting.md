# Embeddings and Vector Basics: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `404 DeploymentNotFound` | The `embedding` deployment is missing | Check module 01, step 5 |
| `zip() argument is longer` | You compared vectors of different sizes | Use one model for all texts |
| All scores are close together | Normal for short, similar texts | Look at the order, not the absolute value |
