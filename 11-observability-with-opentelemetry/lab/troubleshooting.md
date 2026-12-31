# Observability with OpenTelemetry: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Nothing arrives | The connection string is empty | Run `scripts/write-env.sh rg-ai-labs` and restart the API |
| Nothing arrives yet | Ingestion takes a few minutes | Wait, and widen the time range |
| Requests appear without child spans | The child spans are not grouped under the request in the view you opened | Open the end-to-end transaction view |
| Data stops during the day | The 1 GB daily cap in the template was reached | Find what is so chatty before you raise the cap |
