---
name: grill-implementation
description: "Implementation-level pressure-test of a single slice before writing code. If the story has acceptance criteria but no approach, drafts one first. Validates the slice's mechanics against the codebase via composable per-stack packs (.NET + TS-web/React complete; TS-node/Angular/Ruby/Go stubs) — reuse of existing affordances, read-path minimalism, interface spec-gaps (cancellation, error contract, observability, idempotency), vacuous success (a test or check that can pass without checking what it claims, test doubles included), the impact of any type/schema change or added or changed resource, cross-boundary contract drift, and cross-workspace dependency-graph compatibility — then maps each acceptance criterion to test cases. Use at issue-start once the architecture is settled (ADRs/grill-architecture done) and you're about to implement. For a finished diff before PR, use review instead. Does not re-litigate naming, folder, layer or port-shape. Output: the slice approach, a fix-now list, and a test list traced to the acceptance criteria. No ADRs."
---

<what-to-do>

Pressure-test the concrete mechanics of one slice — the code you're about to write — against what the codebase already provides. For each derived value, read query, new interface, schema change, and cross-workspace import in the slice, ask whether it reuses what exists, moves only what it reads, closes the gaps the spec omitted, and survives the dependency graph it touches.

Ask questions one at a time. If a question is answerable by grepping or reading the codebase, do that instead of asking — these are factual checks, not preferences.

This skill is **validation**, not discovery. It takes the slice's prescription as input and vets it. When the story arrives with acceptance criteria but no approach, there is nothing to vet yet: draft one from the criteria and recon first (see *Draft the approach*), then vet that. It does not wander the codebase hunting for unrelated improvements (that's `improve-codebase-architecture`), and it does not re-open layering / naming / folder / port-shape (that's `grill-architecture`, and those are inherited as settled). Stay inside the slice.

</what-to-do>

<supporting-info>

## Stack packs

The lens *principles* below (reuse, read-path minimalism, spec-gaps, vacuous success, impact sweep, contract drift, workspace compat) are **stack-agnostic**. The concrete **tells live in per-stack packs** in this skill's own `references/stacks/` (self-contained — grill-architecture keeps its own architecture-altitude packs separately):

- `*.csproj` / `*.sln` → [references/stacks/dotnet.md](./references/stacks/dotnet.md) — complete
- `tsconfig.json` + **front-end** markers (`react`/`@angular/core`/`vue`, Vite/bundler, an `index.html`) → [references/stacks/ts-web.md](./references/stacks/ts-web.md) — complete; **compose with a framework overlay**: `react` dep → [react.md](./references/stacks/react.md), `@angular/core` dep → [angular.md](./references/stacks/angular.md)
- `tsconfig.json` + **Node server** markers (`@nestjs/*`/`express`/`fastify`/`koa`, a server entry, an ORM like Prisma/TypeORM, **no DOM**) → [references/stacks/ts-node.md](./references/stacks/ts-node.md) — stub
- `Gemfile` → [references/stacks/ruby.md](./references/stacks/ruby.md) — stub; `go.mod` → [references/stacks/go.md](./references/stacks/go.md) — stub

**TypeScript hosts two stacks** — a browser SPA (`ts-web`) and a Node server (`ts-node`) — so `tsconfig.json` alone is ambiguous; disambiguate by dependencies (markers above).

Detect the stack during recon and **load the matching pack now**; packs compose, so a TS front-end loads `ts-web.md` *and* its overlay. A slice that spans back-end and front-end (or a full-stack TS monorepo) may load two packs. If the stack isn't covered, use the .NET pack as the worked example and flag the gap. If a lens doesn't bind to this slice, say so rather than force-fit.

## Stay at slice altitude

`grill-architecture` settled the hard-to-reverse picks (naming, folder, layer, port shape) upstream — inherit them, don't re-open them. This skill validates the slice's reversible mechanics and produces a fix list, no ADRs.

The firewall against `improve-codebase-architecture`: this skill asks "does *this slice* reuse the affordance that already exists?" — slice-local, one call site. The codebase-wide question ("should these N call sites consolidate into one deep module?") is out of scope; punt it up rather than expanding the slice.

## Recon before grilling

Walk these first — they're cheap and they collapse most questions into auto-resolves:

1. **Inherited decisions.** Read the parent issue / epic and `docs/adr/` for the area. Layering, naming, and folder placement are settled upstream — note them so you don't re-grill, and so reuse questions cite the right home. Questions `grill-feature` parked for implementation are candidate Qs — put each on the slate, or say why it doesn't bind. One about code another story builds (a dependency's job, another service's query) doesn't bind: move it to that story's ticket. Only the contract this slice exposes to it stays here.
2. **Affordances on touched modules.** For each entity/module the slice touches, grep for existing helpers, computed members, utilities, or clients that already name the rule or own the behaviour (the pack lists the stack's affordance idioms). Anything the draft open-codes that already exists is a reuse candidate.
3. **Sibling read/write paths.** Find the nearest existing read and write in the same feature. Note whether the read moves only what its caller consumes, and the stack's over-fetch idiom (the pack lists tells). The slice should match the sharper of the two, not the looser.
4. **Workspace edges.** If the slice introduces an import from a shared workspace lib (`workspaces:` package, `file:`-linked dep) that this consumer doesn't already pull through, flag it now — first crossings reshape the dependency graph and surface latent version/tsconfig mismatches.
5. **Cross-boundary contracts.** If the slice changes a server VM/DTO, grep the front-end for a hand-mirrored type (often a `// Mirrors <Namespace>.<Vm>` comment, or a `res.json() as T` cast). No compiler edge crosses the HTTP boundary, so the mirror drifts silently — note it now so the change-shape question knows to sweep it.
6. **Sibling registrations.** If the slice adds a resource that isn't a type — a scheduled job, worker, queue, alert rule, feature flag, config knob, health check — name the nearest existing sibling of that kind and grep the repo for its name. Every file that mentions it (a watchlist query, a monitoring doc's table, a settings template, IaC parameters) is the registration checklist the impact sweep runs the new resource against. If the slice instead changes what an existing one does, the resource is its own sibling: grep its name and what it gates or acts on, and every file that states its old behaviour joins the checklist.

Surface recon as a short bullet list in the preamble — one line per load-bearing finding (affordance found, sibling read shape, ADR state, workspace edge). Pack topic + fact per bullet; drop prose connectives and non-load-bearing paths. Detailed excerpts belong inside the question that consumes them.

## Draft the approach

If the story already states how it will be built, skip this — vet what's there. If it has acceptance criteria but no approach, draft one after recon, before the slate. Write it the way the team would: short, and only what the lenses need to bite on —

- the modules and entry points the slice touches, and the sibling it follows
- each read and write, and what it moves
- new or changed types, contracts and schema
- how each acceptance criterion is met — one line per criterion, so a criterion nothing satisfies shows up now

Build it from the inherited decisions and the recon, preferring the sibling's shape and the affordances you found; where recon leaves a real choice, pick one and let the grill challenge it. Then run the lenses on the draft exactly as if the user had written it — a draft you wrote is not exempt. Mark it as a draft: the approach is the team's to edit or approve.

## Preamble format

```
Recon:
- <inherited ADRs / parent scope relevant to this slice>
- <affordances found on touched modules>
- <sibling read/write shape>
- <workspace edges / cross-boundary contracts, if any>
- <registration sites, if the slice adds a non-type resource or changes what one does>

Approach (draft — omit if the story has one):
- <touched modules / sibling followed>
- <reads and writes>
- <new or changed types, contracts, schema>
- AC1 → <how it is met>

Auto-resolved:
- A1  <decision>                       (Reason: <one-line reason>)

Grill slate:
Q1  <topic label, 2-5 words>
Q2  <topic label, 2-5 words>
...

Proceed with Q1?
```

Auto-resolve a question only when recon gives a single dominant signal with no conflict — e.g. the sibling read path already moves only what's consumed and the slice just needs to match it. When a real trade-off exists (reuse vs inline a rule that's subtly different here; lean vs full read when the writer also mutates), grill it.

## During the session — the lenses

Run the lenses that apply to the slice. Not every slice hits every lens; skip the ones with nothing to bite on, and say so rather than padding. Each lens below is the stack-agnostic *principle*; the concrete tells (and recommendation skew) for the detected stack live under the matching heading in the loaded pack — **run the lens, then apply the pack's same-named section.**

### Reuse affordances

When the draft encodes a derived predicate, mapping, or computed value inline — or hand-rolls boilerplate (a fetch, an auth header, a client) — check whether a named affordance already exists. Reuse beats reinvent: a rule named in one place changes in one place. → **Pack: *Reuse affordances*** for the stack's affordance idioms and dead-affordance tells.

If the rule conceptually belongs on an entity/module but no affordance exists yet, offer "add it there" as an option — not just "inline it." But keep it slice-local: add the one affordance this slice needs, don't refactor every sibling that open-codes it — that's an `improve-codebase-architecture` job.

### Read-path minimalism

A read should move only the fields/rows the consumer uses — **volume, not shape** (shape is the contract lens). Over-fetch is waste and, on a mutable backend read, accidental-mutation risk. Route findings: **slice-local** where the slice controls the fetch; **blocker** where the fix is a leaner endpoint/contract upstream; **`N/A`** where the read is already lean or its shape is fixed upstream. → **Pack: *Read-path minimalism*** for the stack's tells.

### Spec-gap checklist on every interface

For each interface or type the slice defines — including any this grill introduces — check the gaps a spec almost always omits, because they're costly to retrofit once callers exist: cancellation, exception/error contract, ambient state (clock), exhaustive result/outcome types, resource disposal, observability, idempotency. The pack carries the stack's concrete checklist (the idiom for each gap). → **Pack: *Spec-gap checklist*.**

When a question introduces a new type the spec didn't name, run this checklist against it before moving on — the gap won't surface on its own, precisely because the spec never anticipated the type.

### Vacuous success

When the slice produces a verdict — a test, a smoke or health check, a validation, a job that reports success, an alert rule — ask whether it can report success without having checked what it claims to check. Specs list what a check asserts; they almost never say what happens when the thing to check isn't there, so this gap ships green and is found late, if at all. Five shapes:

- **Shrinking input** — the cases come from something discovered at runtime (a menu, a directory listing, a query, config) that can come back smaller or empty, and the check then quietly covers less. When the check *replaces* something (a manual checklist, an old monitor), it must assert the floor it is meant to cover — named members or a minimum count — and fail when that floor isn't met.
- **Swallowed failure** — a skip, catch, early return or default that turns "couldn't check" into "fine".
- **Oracle too weak to fail** — an assertion loose enough that the broken state satisfies it too: any text, any element, a count ≥ 0. Name one realistic broken state and confirm the assertion rejects it.
- **Oracle the double already satisfies** — the stub, mock or fixture supplies exactly what the assertion checks, so the code under test contributes nothing to the result: a dependency stubbed to throw `X` under a case that asserts `X` is thrown passes with the production catch / count / rethrow deleted wholesale. Unlike a weak oracle it reads specific; it is true through a path that bypasses the code under test. Check it by deleting that code in your head — if the case still passes, assert a discriminator only the production path can produce: the wrapped type, a message it composes, the retry it counted, the state it left behind.
- **Double more permissive than the real dependency** — the fake accepts what production rejects, so the suite stays green everywhere the real thing isn't: an in-memory data provider that evaluates a query the real one cannot translate, a fake that never times out or throttles, a fixture already in a shape the wire never sends. The failure then lands on the first deployed run, not in CI, and for a job or timer that means failing every invocation. The tell is **precedent**: the repo already runs this kind of code against the real thing — a translation, integration or contract test class — and this slice's code didn't get one. Add the case at that seam; where the repo has no such seam, say so and route it as a blocker rather than letting the fake stand in for coverage it can't give.

A slice whose verdict guards or replaces something puts these on the fix-now list; they're one-line guards now and invisible later. `N/A` when the slice produces no verdict, or when empty is a legitimate success (a list endpoint returning `[]`). → **Pack: *Vacuous success*.**

### Cross-cutting impact sweep

For each schema / type / contract change in the slice, sweep the blast radius before finalizing; mark each item mandatory / optional / N/A. Post-merge discovery costs far more than pre-implementation discovery.

**Registrations, not only types.** A changed type propagates through code that references it, so the compiler and a grep on the type name find the sites. A resource the slice *adds* that is not a type — a scheduled job, worker, queue, alert rule, dashboard, feature flag, config knob, health check, route, permission — propagates instead through places that name it in files nothing in the code points at: a liveness watchlist query, a monitoring doc's table, the checked-in settings template, an access list. No compiler edge and no type-name grep reaches those, so the slice ships the resource live and half-registered — a knob sitting at its code default in every environment, a job no probe watches. Sweep them for each non-type resource the slice adds, and for one it removes (its registrations now point at nothing).

The tell is **asymmetry against the nearest sibling**: grep the repo for the name of an existing resource of the same kind — the timer added last quarter, the neighbouring alert rule, a sibling config key — and list every file that mentions it. Each of those files is a registration the new resource owes, or a deliberate `N/A` with a reason. The sibling's file set is also the ceiling: a site the repo doesn't have for the sibling isn't one this slice has to invent. Written rules count as registrations — a doc table that states the rules explicitly, a runbook, an example settings file.

A resource whose behaviour the slice changes — a check that now compares against something else, a job on a new schedule, an alert at a new threshold — keeps its registrations and its types, so nothing breaks, but every written rule describing it now states the old behaviour. Its own name is a weak grep: a doc usually names what the resource gates or acts on (the attribute a check enforces, the queue a job drains), not the script or job itself. Grep both, and put each sentence that states the old behaviour on the sweep. The files that state it are also the ceiling: a doc the repo doesn't have isn't one this slice has to write.

→ **Pack: *Impact sweep*** for the stack's call-site / fixture / mapping / migration tells and its registration sites.

### Cross-boundary contract drift

When the slice changes a server VM/DTO that a front-end re-declares **by hand**, the mirror does not move with it — no compiler edge crosses the HTTP boundary, so a rename/retype/added-field drifts silently until it fails at runtime. The `res.json() as T` cast is the tell: it manufactures confidence the wire never earned. For each server contract the slice touches, sweep its hand-mirror.

Watch for:

- A server field renamed, added, removed, or retyped, with a hand-written front-end type mirroring it (often a `// Mirrors <Namespace>.<Vm>` comment) that the slice leaves untouched
- A declared type the wire can't deliver — `Date` on a field that serializes as an ISO string (so `.getTime()` / `<` sorts lie), an enum union for a value the server sends as an int, a non-null field the server may omit
- An `res.json() as T` boundary with no runtime parse (zod/io-ts) — a renamed field arrives as `undefined`, not a compile error
- Asymmetry: the server's read VM gains a column the front-end type and render path never learn of (dead data), or the front-end still expects a field the server stopped sending

When flagging, name the server field + its wire type against the front-end's declared type. The mismatch is the argument. Fix options: validate/parse at the boundary, or — if hand-mirroring stays — treat the mirror as a contract the slice must edit in lockstep, and flag it as a blocker when it spans repos. Keep it slice-local: fix the one contract this slice's change touches; "adopt codegen / a shared validated http client" across all call sites is an `improve-codebase-architecture` punt. → **Pack (front-end): *Impact sweep + contract drift*** for the stack's mirror tells.

### Cross-workspace dependency-graph compat

When the slice adds an import from a shared workspace lib that this consumer didn't previously pull through its barrel, treat it as a **first-crossing** event — importing reshapes the graph tsc and the bundler traverse, so latent version/tsconfig mismatches surface only once the new path crosses the boundary. Probe with a POC import + `tsc -b` / `npm run build` against the consumer before signing off; static recon can't see what tsc refuses to compile once the graph shifts.

Load **REFERENCE:** [workspace-compat.md](./references/workspace-compat.md) for the watch-for list and the collision options when this lens fires.

## Map acceptance criteria to tests

Once the slate is settled, draft the slice's tests from its acceptance criteria — the list `implement` drives its TDD from.

- **Automatic** — for each criterion, the positive case, the negative case, and the edge cases the refinement scenarios surfaced. Name the seam each runs at (unit, integration, end-to-end), matching where the sibling's tests sit.
- **Manual** — only what can't be automated, as concrete steps with the expected result.

Every case traces to a criterion or a refinement scenario; label it with the criterion's number. A case that traces to nothing is padding — drop it, or, if it guards real behaviour, the story is missing a criterion: raise that as a question for the story's owner rather than writing the criterion yourself. A criterion with no automatic case and no manual step is a gap — say so. When you're vetting a test list someone else wrote, name each criterion it misses before you add cases for it ("your list has no case for criterion 2"); otherwise the added cases hide that the list had a hole, and the author doesn't learn to look for it. Coverage should reflect real domain scenarios, not every pattern a test generator can enumerate.

Run *Vacuous success* on each drafted case: name the broken state it must reject, and tighten the assertion if it wouldn't. Where a case leans on a double, confirm the production path — not the double's own behaviour or a fake more permissive than the real dependency — is what makes it pass.

**Unreached branch.** For each negative or sibling case whose criterion names a field the production code decides on, name the branch the case has to reach and confirm that branch reads that field. A predicate that short-circuits ahead of it — a bundle, override or precedence check before the plain comparison — makes the case a sibling on *that* axis instead, so the dimension the criterion names ships untested behind a green test. The assertion is sound here; the input never arrives, so *Vacuous success* doesn't see it. Tells: the fixture leaves the varied field empty or default, because nothing reads it; the case differs from the positive one in more than the single dimension; the criterion's field appears nowhere in the branch the case takes. Fix the fixture so the branch is live — and add the case for the precedence rule itself, which usually nothing covers either.

## Verify facts in-grill

These lenses turn on facts — does the affordance exist, is the column persisted, does the sibling over-fetch, what version is hoisted. Verify with Bash / Read / grep inside the grill before recommending. Memory is not confirmation; don't ship a recommendation with "I think" or punt to "check later." A grill produces decisions.

When an answer follows from a lens already applied earlier in the session, cite it briefly rather than re-derive: "Same as the read shape we settled on Q2 — match it. Confirm?"

## Closing the session

When the grill is done, produce:

1. **Approach** — the slice approach with the settled answers folded in (the draft, if you wrote one, now corrected).
2. **Fix-now list** — concrete changes to the slice, each tied to the question that surfaced it and the lens it came from. This is the deliverable; keep it actionable.
3. **Tests** — automatic cases per criterion (positive, negative, edge, with their seam) and manual steps, each labelled with its criterion; then any criterion without a case, and any missing criterion raised for the story's owner.
4. **Blockers split out** — anything that can't be fixed inside this slice (a workspace version unify, a leaner endpoint upstream, a missing precondition). Flag for the tracker as a separate item.
5. **Punted-up items** — codebase-wide consolidation noticed but deliberately left for `improve-codebase-architecture`, so it's recorded rather than lost.
6. **Offer next step** — draft the approach, fix-now list and tests into the story (its template's sections, if it has them), apply the fixes, or stop. Show the edit and get a yes before changing the ticket.

No ADRs. If a decision here feels ADR-worthy, it was probably an architecture question in disguise — route it back to `grill-architecture`.

</supporting-info>
