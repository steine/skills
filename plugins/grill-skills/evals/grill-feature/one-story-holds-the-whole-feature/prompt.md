---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, positive]
---

Use grill-feature. ACME-395 ('Warehouse staff can return damaged items to the supplier') — I've written it as a single story with these acceptance criteria: staff can register a return; the supplier gets a return notice; the item leaves stock; a credit note is booked when the supplier confirms; staff can see all open returns. Grill it.
