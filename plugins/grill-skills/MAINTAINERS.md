# Maintaining grill-skills

Audience: maintainers and agents **editing** these skills. To *invoke* a skill, read its `SKILL.md` instead — this doc is about how the skills are built and how to change them safely.

## 1. Architecture: spine + packs

Each skill is a stack-agnostic **spine** (its `SKILL.md`) plus per-stack **packs** (`references/stacks/*.md`).

- The **spine** carries each lens's *principle* — stack-neutral, e.g. "a read should move only what the consumer uses."
- A **pack** carries the concrete *tells* for one stack — e.g. `.AsNoTracking()` / `[Projectable]` for .NET, `res.json() as T` for TS.
- Packs **compose** one level deeper for front-ends: a **language pack** (`ts-web.md`) + a **framework overlay** (`react.md` / `angular.md`), loaded together.

Recursion: `spine → language pack → framework overlay`. The spine says *what to check*; the pack says *what it looks like here*.

**Loading.** The spine detects the stack during recon and reads the matching pack(s): `*.csproj`/`*.sln` → `dotnet.md`; `tsconfig.json` + front-end markers → `ts-web.md` + an overlay (`react` → `react.md`, `@angular/core` → `angular.md`); `tsconfig.json` + Node-server markers → `ts-node.md`; `Gemfile` → `ruby.md`; `go.mod` → `go.md`. A repo spanning back-end + front-end loads two.

**One language, two stacks.** A "stack" here is `(language × application shape)`, not language alone. Most languages map to one shape (`dotnet` → server, `react` → browser); **TypeScript maps to two** — a browser SPA (`ts-web`, layered presentation→…→shared) and a Node server (`ts-node`, layered like a back-end, closer to `dotnet.md`). They're disambiguated by dependencies (`react`/`vite` vs `@nestjs`/`express`/ORM, DOM or not), and each is a separate stack with its own packs. This is **not** the front-end/back-end tier axis rejected in §3 — it's two stacks that happen to share a language; the shared TS-language tells (`as T`/zod boundary, DTO-vs-domain, `AbortSignal`, env hygiene) are restated across both, same self-containment cost as everywhere else.

## 2. Two skills, two altitudes

| | `grill-architecture` | `grill-implementation` |
|--|--|--|
| Altitude | hard-to-reverse decisions | reversible, slice-local mechanics |
| Output | revised plan + **ADRs** | **fix-now list** (no ADRs) |
| Packs | architecture lenses | implementation lenses |

Firewall: codebase-wide consolidation is **neither** skill's job — it's punted up to `improve-codebase-architecture`. `grill-implementation` stays inside one slice; if a decision there feels ADR-worthy, it belonged to `grill-architecture`.

`grill-feature` sits before the two altitudes, in the problem space: it lands goal and scope for the stakeholder's ask and splits it into user stories with acceptance criteria. The split is by user value, never by layer, and `grill-architecture` owns any re-cut its decisions force. So the split stays a draft on the feature ticket until `grill-architecture` settles it and creates the story tickets — created any earlier, a re-cut means editing, merging or deleting tickets. It composes Matt's `grilling` and `domain-modeling` by skill name and owns only the scope rules on top — architecture and implementation questions are parked for the two grills, never grilled, and it writes no ADRs. Both grills read the parked list from the issue as candidate questions. It has no packs: the problem space doesn't vary by stack.

`review` sits outside the two altitudes: it's the finish line, run on a finished change. It invokes Matt's `code-review` by skill name and owns only what sits on top: checking findings against the code and the PR discussion, recommending fix now or allow for each, and presenting them per axis. It never adds findings. Don't copy `code-review`'s process into it; then upstream improvements still reach it.

`implement` is the exception to that rule: a copy of Matt's `implement`, because his hardcodes `code-review` as its last step and is too short to wrap. Keep it close to upstream and change only the review step: commit first (the review sees only commits), call `review` against the `HEAD` noted before starting, apply its *Fix now* items, and stop on *Verify first* and *Your call*. When upstream `implement` changes, port the change by hand.

ADRs are written only through `write-adr`. `grill-architecture` hands settled decisions to it by skill name — never by linking its files, which would break the self-containment invariant below. The gate, format and supersession rules live in `write-adr` alone.

The front-end layering the spine re-anchors onto: `presentation ← view-logic ← state (server/client) ← domain ← transport ← shared` (dependencies point down).

## 3. ⚠️ Invariants — break these and it ships broken

- **Self-containment.** Each skill owns its OWN `references/stacks/`. A `SKILL.md` reference resolves relative to *that skill's own directory*, loaded on demand; cross-directory references (a sibling skill OR a plugin-root shared dir) are undocumented and **break when the plugin is installed from a marketplace**. Never link `../other-skill/...` or a plugin-root path — only `./references/...`.
  - **Corollary — do NOT "DRY" the packs.** The `dotnet.md` / `ts-web.md` tells are *intentionally* restated in both skills (one architecture pack, one implementation pack). The handful of idioms duplicated across the two (e.g. `CancellationToken`, DTO shape) is the accepted cost of self-containment. A single "shared pack" file is the exact bug already removed once — don't reintroduce it.
- **Domain-agnostic.** No org / product / system names anywhere — these skills ship to other teams. Evals use fictional `Acme.*`. When a real-world finding motivates a lens, encode the *generic pattern*, never the specific instance.
- **Taxonomy = stack axis only.** One pack per stack. A front-end/back-end *tier* split was considered and rejected: tier equals stack only by org coincidence (mono-stack), it re-binds the skills to one org's stack choices, and it keeps the irreducible per-stack axis underneath anyway. (Note: `ts-web` vs `ts-node` is **not** a tier axis — it's two distinct stacks that share a language; see §1 "one language, two stacks".)
- **`N/A` over force-fit.** If a lens doesn't bind to a stack or a slice, say `N/A` with a one-line reason. Don't invent a tell to fill a section.

## 4. Adding a stack

1. Write **two** files: `grill-architecture/references/stacks/<stack>.md` (architecture lenses) and `grill-implementation/references/stacks/<stack>.md` (implementation lenses). Use `dotnet.md` as the worked reference for both.
2. Wire **detection** in both `SKILL.md`s — marker file → pack link, using `./references/stacks/...` only.
3. **Stub-then-fill.** Seed a few real tells per lens, mark `> **Status: stub.**` with `<!-- TODO -->` markers, and fill from real grills before relying on it. `ts-node`, `ruby`, `go` are stubs today; `angular` is a stub overlay.
4. Front-end stack with more than one framework sharing the language? Split into a language pack + framework overlay (see `ts-web.md` + `react.md` / `angular.md`).
5. Same language, two application shapes (like TS → browser + Node)? Make them **separate stacks** (`ts-web`, `ts-node`), disambiguated by deps in the `SKILL.md` detection block — not a tier flag. Model a back-end shape on `dotnet.md`.

## 5. How the skills are improved

- **Evals.** Each skill has `evals/evals.json` (positive cases the grill *should* catch). `grill-implementation` also has `evals/evals-negative.json` (traps it should *not* over-fire on — e.g. scope-creep that should be punted, not ballooned). **Add an eval whenever you add a lens.** How to run them: §6.
- **The meta-method (how this set was built and should keep growing):** grill **real merges** in a target repo to find where a skill stays silent or cargo-cults a bad precedent; isolate the *generic* pattern behind the miss; encode it as a spine principle + pack tells + an eval. A new lens must **earn its noise** — most of the time conforming to clean precedent is correct, so verify that conforming was the *wrong* call in the motivating case before adding the lens. (The cross-boundary contract-drift lens came from exactly this loop, and so did vacuous success.)
- **Lint.** `python3 scripts/lint_plugins.py` (CI runs it on every push) checks what a model never needs to see: self-containment of every `./references/...` link, `plugin.json` against the marketplace entry, eval ids and names, that every eval case states its assertions, that every suite case's prompt and `skill-fired` grader name its own skill and a case that composes plugins names its own one, and that project namespaces in fixtures start with `Acme.`. Cases written before that rule are grandfathered in `scripts/lint-debt.json` — write a case's assertions and drop its line; never add one. It catches breakage, never behaviour: a lens that stopped firing is the evals' job.
- **The channel in.** Misses found downstream reach this repo as GitHub issues: `review` offers to open one when a fix-now finding is something `grill-implementation` should have caught. Each issue carries the generic pattern only, ready to become a principle + tells + an eval.

## 6. Running the evals

The suite is an instrument, not a gate: run it when you change a skill, never on a schedule, never in CI. CI runs only the lint (§5).

**Where cases live.** Mid-migration there are two formats:

- `plugins/grill-skills/evals/<skill>/<case>/` — `prompt.md` plus one `graders/*.md` per assertion, run by `claude plugin eval`, tagged by skill and `positive`/`negative`. Today: `grill-feature`, plus one `grill-architecture` case.
- `skills/<skill>/evals/*.json` — everything else. Nothing runs these; they are specs waiting for conversion.

A case tests what its skill does once invoked, so its prompt names the skill (`Use grill-feature. …`). Which skill the model picks for an unnamed prompt isn't tested: with no skill named the right answer is undefined, and it hangs on every skill's description at once, so one description change would re-run every batch. Routing rules live in the descriptions; a misroute seen in real use is the evidence for changing one.

**Setup, before every run.** A case that names plugins in `plugins:` gets exactly those: the harness loads each entry and drops the plugin it was pointed at. So a case that composes with another plugin lists `grill-skills` too — `plugins: [grill-skills, mattpocock-skills]` — and the lint checks it does. Each entry must be a copy inside the case dir; a shared copy or a symlink is refused. `python3 scripts/eval_fixtures.py` makes them: `grill-skills` from this working tree, re-copied on every call, and `mattpocock-skills` from your installed plugin cache (it must be installed); `--clean` removes them all. Run it right before each eval, as in the command below, or the run grades the skills as they were at the last refresh. The copies are gitignored, and the `mattpocock-skills` version is pinned in `scripts/eval-fixtures.json` — note it next to any result you keep, or a dependency update reads as your regression.

Scores recorded before 2026-12-01 predate this: those cases named only `mattpocock-skills`, so the harness never loaded `grill-skills` and the runs measured the base model plus Matt's skills.

**Three modes.** From the repo root, always with `--model claude-opus-5-5 --no-publish --trust-plugin` — pin the model, or a change of default reads as a regression too:

| When | Add | grill-feature runs | ≈ cost |
|--|--|--|--|
| Iterating on one skill | `--tag <skill> --runs 1 --ablation none` | 13 | $2 |
| Before a version bump | `--runs 3 --ablation none` | 42 | $7 |
| Adding a lens | `--tag <skill> --runs 3 --ablation with-without` | 78 | $12 |

```bash
python3 scripts/eval_fixtures.py && claude plugin eval ./plugins/grill-skills --tag grill-feature --runs 1 --ablation none --model claude-opus-5-5 --no-publish --trust-plugin
```

The baseline arm (`with-without`) only answers "does the skill add anything here?" — worth asking when a lens is new, never again after.

**Protect the 5-hour window.**

- **Smoke first.** One case — `--case <name> --runs 1 --ablation none` — before any multi-run. A schema error costs nothing; a full run that dies halfway costs everything it ran. Check the `Plugin under test` lines name `grill-skills` before going further.
- **`--max-cost-usd` caps dollars, not quota.** It won't stop a run hitting the usage limit. Runs that die on the limit score 0 without grading: re-run them, don't read the scores.
- **Keep the judge on Haiku**, the default. Raise `--judge-model` only to check that a new judgement-heavy assertion grades reliably — on Sonnet, judging was 30% of a full run's cost.
- **Read a surprising FAIL before acting on it.** On `grill-feature`, the harness's Haiku judge failed replies that Haiku and Sonnet both passed when given the same text outside the harness — 4 of 15 failures checked on 2026-11-09. The report's evidence is the judged text.
- **The headline cost excludes judging.** Per-run `judgeCostUsd` under `--json` holds the rest.

**Reading results.** `plugins/grill-skills/evals/results/<timestamp>/report.html` (gitignored): per-assertion verdicts, three judge votes each. `skill-fired` passes only when the case's own skill fires: its `input_match` names that skill, and the lint checks it does, because an unpinned grader also passes when a composed plugin's skill fires instead. It's display-only under `with-without` and scores under `--ablation none`. A case with no assertion graders scores 1.00 by construction — which is why the lint requires them.

**What the judge sees.** An `llm` grader judges only the run's **last assistant message** — the default `focus: last_message`. Two consequences for a skill that interviews:

- **Assertions describe round one.** The run is one user turn, so the reply is the first round of questions, not the session's closing output. Assert what that round must contain: the right questions, each with a recommended answer; architecture and implementation parked; nothing that is the stakeholder's to decide presented as settled. Closing behaviour (the story split drafted onto the ticket, provisional criteria naming an open question) needs a case that seeds the earlier rounds with `context.history_file` in a `case.yaml`; none exists yet.
- **Keep the round in the last message.** Every case sets `disallowed_tools: [Agent, Task, TaskStop]`. Given a subagent, the skill sends recon to a background Explore, posts its round, then writes a short trailer when the subagent returns — and the judge grades the trailer. `focus: trace` is no way around it: an llm judge sees only the first and last 12 trace messages, and the round falls in the middle.
