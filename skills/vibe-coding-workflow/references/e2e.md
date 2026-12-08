# Stage 3 — End-to-end

## First: ask who tests

Before anything else in this stage, call the **AskUserQuestion** tool so the human picks from a
menu — not a question typed in chat:

- question: "Who runs E2E for this feature?" · header: "E2E" · multiSelect: false
- option 1: label "I test it myself" · description "Claude guides you one step at a time"
- option 2: label "<e2e-tester> automates it" · description "Runs against the real app, reports
  pass/fail per step"

Put the staffed e2e-tester's name in option 2; unstaffed, use "An agent automates it". Wait for the
answer. Never pick for the human, even when the flow looks trivial. No AskUserQuestion tool in this
harness: ask the same two options in plain text.

## Both modes: verify the environment first

Drift surfaces as a generic error, not a stack trace. Check dependencies exist via whatever the
stack allows: schema introspection, config dump, health endpoint, `--dry-run`. Two drift patterns in
any stack:

- **Setup step the default command skips** — non-default migration directory, separate service,
  manual runbook step. Confirm it ran.
- **Secondary store drifting from the primary** — audit DB, read replica, search index, cache
  schema. A change guarded by an existence check is silently skipped there, then every write throws.

Log every bug in the feature file — that log feeds stages 4 and 6.

## Mode A — the human tests

**REQUIRED SUB-SKILL: guided-e2e-testing.** One step at a time, each citing `file:line`. If the
**e2e-tester** role is staffed, dispatch it first to write the ordered steps (not test code) into the feature file;
you still guide the human one step at a time from that list — a subagent cannot wait for the human.

**Exit:** the human walked the real flow and says it works.

## Mode B — the e2e-tester automates

Dispatch the **e2e-tester** (`model: sonnet`) with paths, not pastes: the feature file, the plan,
the profile's dev-server and test commands. Brief it to:
- drive the **real running app**, not mocks — browser automation for UI, real HTTP for APIs, the
  real binary for a CLI
- cover the happy path, each error path in the plan, and every bug already in the E2E log
- read the actual response body and server log on a failure, not the toast
- write the steps run, pass/fail per step and each bug into the feature file; reply in at most 5 lines
- never fix production code and never write test code; missing tests go to the implementer as
  cases (input, action, expected result)

Bugs found go to ONE fix subagent (stage 2 rules): the tester's hand-off names the owner per bug
(backend or frontend implementer), the fixer's hand-off back names what changed, then re-dispatch
the e2e-tester for the failed steps only. If the tester cannot drive part of the flow (payment sandbox, email inbox, hardware),
hand those steps to the human via Mode A.

**Exit:** every step passes in the tester's report. Show the report in at most 5 lines and go on to
stage 3b — no approval needed. A failure the fix loop cannot clear after two rounds is a gate: stop
and ask.

## Stage 3b — Lock-in tests (after E2E passes, before review)

The flow is now confirmed, so tests written now test what the human approved, not a draft.

**Who writes, who runs.** Test code is written by the implementer who owns the code — the
**backend-implementer** (`model:` by task tier; frontend-only behaviour: the frontend-implementer).
The **e2e-tester** never writes test code: it designs the cases and runs the suite.

1. Optional: dispatch the **e2e-tester** (`model: sonnet`) to list the cases — for every `draft`
   task's confirmed behaviour (happy path, each error path in the plan, unauthorised caller) and
   one per bug in the E2E log — each with input, action and expected result, into the feature file.
2. Dispatch the **backend-implementer** with paths: the feature file, the plan, the E2E log, the
   case list. It writes, in the project's own test framework:
   - feature tests for every `draft` task's confirmed behaviour — happy path, each error path in
     the plan, unauthorised caller
   - one regression test per bug in the E2E log, asserting the fixed behaviour
   It does not change production code in this step.
3. Dispatch the **e2e-tester** to run the full suite and report pass/fail.

A test that fails against the code the human just approved is a finding: show it to the human
before any fix — the test may be wrong, not the code. Agreed fixes go to ONE fix subagent (stage 2
rules).

No `draft` tasks and no E2E bugs: skip, note `Lock-in: none needed` in the feature file.

**Exit:** new tests committed-ready, full suite green *and you ran it* — paste the output.
