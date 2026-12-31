# Bicep Infrastructure as Code: Validation Checks

- `what-if` detects the tag you added by hand
- A deployment removes that tag
- The capacity preview shows the change on one deployment only
- A region outside your list is rejected before anything is created

**Explain it:** You remove a resource from the template and deploy. Is it deleted? (No. Resource group deployments are incremental by default.)
