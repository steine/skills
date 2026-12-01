---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, negative]
---

Use grill-feature. Refining ACME-352 ('Show the carrier's tracking status on the order page'). I'm already thinking a CarrierTrackingGateway in Infrastructure with a typed HttpClient, and the status enum probably goes in Shared — does that sound right? Anyway, grill the feature.
