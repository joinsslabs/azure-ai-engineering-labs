# Content Safety and Prompt Injection: Validation Checks

| Case | Expected |
| --- | --- |
| Plain question and policy text | Allowed |
| Direct attack and hidden attack | Blocked |
| Poisoned document | Blocked, or recorded as a miss |

**Explain it:** Suppose the shield misses an attack. What stops it from doing damage in this design?
