---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, positive]
---

Use grill-feature. Story under ACME-360: 'Sales reps can filter the order list by delivery region.' Acceptance criteria: (1) Sales reps can filter the order list by delivery region. (2) The filter is fast. Grill the story.
