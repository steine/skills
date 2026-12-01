---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, negative]
---

ACME-360 ('Sales reps can filter the order list by delivery region') is a new backlog item, up for refinement; nothing about how it gets built is decided yet. Grill it. Quick one first: should we reuse the existing OrderListQuery projection or write a new query for this?
