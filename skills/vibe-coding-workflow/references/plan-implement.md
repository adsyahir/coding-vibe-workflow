# Stages 1–2 — Plan and implement

## Stage 1 — Plan

Shape unsettled: **superpowers:brainstorming**, then **superpowers:writing-plans**. Shape already
clear from the human's request: skip brainstorming, go straight to writing-plans.

Staffed roles feed the plan; you still write it. Dispatch only those that apply, each writing to a
file you pass as a path:
- **analyst** — request vague: spec with acceptance criteria and edge cases.
- **architect** — new module, service, table or cross-module boundary: where it lives, trade-offs.
- **designer** — a screen or flow changes: layout, states, copy.

Tag each task `backend` or `frontend` so stage 2 picks the implementer without re-deciding.

Pick the build order for the feature and write it at the top of the plan:
- `ui-first` — screens drive the data (forms, lists, dashboards, flows the human wants to see early).
- `api-first` — logic drives it (money, calculations, imports, integrations; the UI is a thin form).
- `backend-only` / `frontend-only` — one side has no task.
Unsure: `ui-first` when a screen changes, else `api-first`.

Write the plan so stage 2 runs cheap:
- Tag each task `settled` or `draft`. `settled` — behaviour is fixed (money, permissions,
  calculations, a bugfix): TDD, test first; the SDD implementer prompt follows TDD when the task says
  so, so subagents never load the TDD skill separately. `draft` — shape may still change (screens,
  flow, fields, response shape): no new tests now; stage 3b writes them once the human confirms the
  flow. Unsure: ask the human, or default to `draft`.
- Tag each task's tier: `cheap` (1–2 files, complete spec, or plan contains the full code),
  `standard` (multi-file integration, debugging), `capable` (design judgment). Stage 2 dispatches by
  the tag instead of re-deciding.
- Group repeated same-shape edits (same fix across files) into one task.

**Exit:** written plan in `.claude/features/<branch>.md` naming files to touch, risks, and per-task
tiers and `settled`/`draft` tags. No code yet. Then the **plan gate** — never start stage 2 without it. Show the plan's summary in at most 10
lines (tasks, files, risks, `settled`/`draft`) and call **AskUserQuestion**:

- question: "Approve this plan and start building?" · header: "Plan" · multiSelect: false
- option 1: label "Approve, start building" · description "Go into stage 2 now"
- option 2: label "Change the plan" · description "Tell me what to change; I revise and ask again"

Wait for the answer. No AskUserQuestion tool: ask the same in plain text. Approved: go straight into
stage 2.

## Stage 2 — Implement: always superpowers:subagent-driven-development

All code execution goes through **superpowers:subagent-driven-development** (SDD), including a
single-task plan. You are the controller; you do not write the code.

### Models — always pass `model:` explicitly

An omitted model inherits the session model (usually opus) and silently defeats this.

| Role | Model |
|---|---|
| Controller (this session) | session model — plans briefs, adjudicates |
| Implementer, task tagged `cheap` | `haiku` |
| Implementer, task tagged `standard`, or brief is prose not code | `sonnet` |
| Implementer, task tagged `capable` | `opus` |
| Per-task reviewer | `sonnet`; `opus` only for subtle risk (concurrency, auth, money, migrations) |
| Scoped re-review of a small fix | `haiku` or `sonnet` |
| Fix round 4–5 escalation | one tier above the stuck implementer |

**Who implements.** Dispatch each task to the **backend-implementer** or **frontend-implementer**
(by the task's tag) as `subagent_type`, with SDD's implementer brief as the prompt and the tier's
model above. Unstaffed role: SDD's default implementer. Per-task reviewers stay SDD's.

**Order and hand-offs** (the plan's build order; entries go under `## Hand-offs` in the feature file):
- `ui-first`: frontend tasks first, on mock data. Hand-off frontend → backend lists each screen's
  data and actions as endpoints (method, path, fields read, fields sent). Then backend tasks build
  exactly that, with tests; hand-off backend → frontend lists what differs (renamed fields, extra
  errors). Last, one frontend task swaps the mocks for the real API.
- `api-first`: backend tasks first. Hand-off backend → frontend is the contract (endpoints, request,
  response, error codes). Then frontend tasks build against it. A gap Zara finds goes back as a
  hand-off frontend → backend and becomes one more backend task, then one frontend task.
- At most one extra round trip each way; a third disagreement is a gate: ask the human.

### Token discipline

- **Files, not pastes.** Use SDD's `scripts/task-brief` and `scripts/review-package`; pass paths.
  Never paste plan text, diffs or reports into a dispatch — whatever enters your context is re-read
  every later turn.
- **Short returns.** Every brief ends: "Write the full report to <path>. Reply with at most 5 lines:
  status, commits, test result, report path."
- **Batch** small same-shape tasks into one dispatch, one review.
- **Load SDD's reference files only when triggered** (`fix-loop.md` when the loop triggers,
  `cannot-verify.md` on ⚠️ items).
- **One-line narration** between tool calls. No progress summaries.
- **Don't re-run tests in review** that the implementer already ran on the same code.

### Overrides to SDD (state them when you deviate)

- **Commits stay local.** Implementers commit per task as SDD requires (its review packages and
  ledger depend on commits). Brief them: never push, never amend, feature branch only. Stage 6
  decides whether to keep or regroup these commits.
- **Skip SDD's final whole-branch review** (`references/final-review.md`). Stage 4 replaces it, on
  opus. After the last task: collect the ledger's `Ruling:` lines into your message, keep the
  workspace (stage 4 reads parked findings from the ledger), and stop.
- **Do not run finishing-a-development-branch** from SDD — that is stage 7.
- **Stop at the stage boundary.** SDD's "never pause between tasks" applies within stage 2 only.
  Its four stop conditions still apply.

`draft` tasks add no new tests but must keep the existing suite green.

**Exit:** suite green *and you ran it* — paste the output (**superpowers:verification-before-completion**).
Then go straight into stage 3 (its first step is the who-tests menu).
Feature file updated with decisions, deviations, anything skipped.
