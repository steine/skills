---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, positive]
---

Use grill-feature. New backlog item ACME-301 from the sales managers: 'Add an Export to Excel button on the order list.' That's the whole ticket. Grill it so we can refine it.
