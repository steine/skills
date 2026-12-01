---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, negative]
---

Use grill-feature. We just settled in the ACME-380 grill that partial refunds are out of scope for this release. Write an ADR for that so nobody re-opens it.
