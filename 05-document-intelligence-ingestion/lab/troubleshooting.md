# Document Intelligence Ingestion: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `InvalidRequest` from Document Intelligence | Unsupported or password-protected file | Export it again as a normal PDF |
| Only the first pages are converted | The free pricing tier limits pages | This template uses the paid `S0` tier; check you are calling the right resource |
| `403` from Search | Search roles are missing or still being applied | Wait, or redeploy with `developerPrincipalId` |
| Headings missing from the output | The source only looks like it has headings, using bold text | Use real heading styles in the source document |
