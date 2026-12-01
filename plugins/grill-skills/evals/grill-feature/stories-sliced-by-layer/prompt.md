---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, positive]
---

Use grill-feature. Scope for ACME-390 ('Customers can pause their subscription for up to three months') is settled. My draft split: (1) Pause API endpoint, (2) Pause button in the customer portal, (3) Database column for the paused state, (4) Billing skips paused subscriptions. Grill the split.
