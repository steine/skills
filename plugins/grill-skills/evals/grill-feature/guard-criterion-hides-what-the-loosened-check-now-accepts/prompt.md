---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, positive]
---

Use grill-feature. Story under ACME-470: 'Invoices exported from the new billing portal import without manual editing.' The importer rejects them today because it requires the header row to match the old export exactly; the fix is to match headers loosely. Acceptance criteria: (1) A file exported from the new billing portal imports successfully. (2) The import still rejects a file with no rows. Grill the story.
