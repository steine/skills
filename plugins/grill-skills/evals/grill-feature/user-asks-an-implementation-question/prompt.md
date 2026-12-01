---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, negative]
---

Use grill-feature. Grill ACME-360 ('Sales reps can filter the order list by delivery region'). Quick one first: should we reuse the existing OrderListQuery projection or write a new query for this?
