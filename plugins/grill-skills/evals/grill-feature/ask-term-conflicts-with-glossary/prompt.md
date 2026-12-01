---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, positive]
---

Use grill-feature. Our CONTEXT.md defines **Customer** as the company that signs the contract and **User** as a person who logs in on a Customer's behalf; it says to avoid 'account'. Stakeholder ask ACME-325: 'When an account is suspended, all its users should be logged out and the account owner gets an email.' Grill the feature.
