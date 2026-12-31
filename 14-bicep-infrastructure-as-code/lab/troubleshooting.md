# Bicep Infrastructure as Code: Troubleshooting

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `RequestConflict` on a model deployment | Another change to the same account is still running | Wait and try again |
| `RoleAssignmentExists` | The same role was assigned by hand under another name | Delete the manual assignment |
| `what-if` lists many unexpected changes | Noise, or parameters that differ from the last deployment | Compare with the parameters stored on the deployment named `main` |
