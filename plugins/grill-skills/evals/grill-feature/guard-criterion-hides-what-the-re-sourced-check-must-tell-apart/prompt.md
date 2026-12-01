---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
plugins: [grill-skills, mattpocock-skills]
tags: [grill-feature, positive]
---

Backlog item ACME-512 is up for refinement; nothing about how it gets built is decided yet. The story: 'The follow-up migration check compares against what production actually runs.' Today a PR check lets a follow-up migration merge once the migration it follows is in the most recently published release, but a published release isn't in production when its production deploy failed or was cancelled. The story makes the check compare against the release deployed to production. Acceptance criteria: (1) With a published release whose production deploy failed or was cancelled, the check compares against the release before it. (2) When no production deploy can be found, the check fails with a clear message. Grill the story.
