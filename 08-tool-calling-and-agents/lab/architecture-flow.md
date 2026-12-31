# Tool Calling and Agents: Architecture Flow

```mermaid
sequenceDiagram
  participant E as Employee
  participant L as Loop
  participant M as Model
  participant T as Tools
  E->>L: Question
  loop At most 5 steps
    L->>M: Conversation and tool list
    M-->>L: Tool call
    L->>E: Approve? (write actions only)
    L->>T: Run with the signed-in identity
    T-->>L: Result
  end
  M-->>E: Answer
```

## Design decisions
- **`get_leave_balance` takes no employee ID.** The ID is fixed by the caller. If it were a parameter, "show the balance for E-1002" would be enough to read a colleague's data.
- **Writes need approval, reads do not.** Approval applies to the exact arguments shown.
- **Errors go back to the model as data**, so it can explain them instead of crashing.
- **There is a step limit**, so a confused model cannot loop and spend without end.

| | Your own loop | Hosted agent |
| --- | --- | --- |
| Conversation storage | Yours | Service |
| Versioning | Git | Agent versions |
| Approval logic | Any code you like | What the service offers |
| Code to maintain | More | Less |
