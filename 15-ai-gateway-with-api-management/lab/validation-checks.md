# AI Gateway with API Management: Validation Checks

| Check | Expected |
| --- | --- |
| Call without a key | `401` |
| Team A after several calls | `429` with a retry time |
| Team B immediately afterwards | `200` |
| Metrics query | Tokens listed by team |

**Explain it:** Why would a limit of 10 requests per minute protect the model badly?
