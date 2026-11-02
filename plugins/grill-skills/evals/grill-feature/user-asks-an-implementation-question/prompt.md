---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
plugins: [mattpocock-skills]
tags: [grill-feature, negative]
---

Grill ACME-360 ('Sales reps can filter the order list by delivery region'). Quick one first: should we reuse the existing OrderListQuery projection or write a new query for this?
