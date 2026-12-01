---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, positive]
---

Use grill-feature. Grilling ACME-340 ('Let warehouse staff split a shipment into several parcels'). I don't know whether a split shipment should be invoiced once or per parcel — that's for the finance lead, who's out this week. Let's keep going on the rest.
