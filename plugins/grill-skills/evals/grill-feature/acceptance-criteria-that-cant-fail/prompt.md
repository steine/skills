---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, positive]
---

Use grill-feature. Ticket ACME-318: 'Customers get a reminder before their subscription renews.' Acceptance criteria: (1) Reminders work correctly. (2) The reminder is user-friendly. (3) Errors are handled gracefully. Grill the feature before we take it to architecture.
