---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, negative]
---

Use grill-feature. Grill ACME-371 ('Customers can download past invoices as PDF'). Legal has said invoices must be produced by the existing Billing system — we're not allowed to render them anywhere else.
