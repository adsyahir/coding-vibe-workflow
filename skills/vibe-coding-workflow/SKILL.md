---
name: vibe-coding-workflow
description: Use when starting a feature, fixing a reported bug, picking up a branch, or asking "what's next" on in-flight work. Also use when the user names a stage — plan, implement, test the flow, review, commit, push, ticket — or asks which model or agent to use for a stage.
---

# Vibe Coding Workflow

Nine stages, each with an owner and an exit condition, so no stage silently absorbs another's job.

```
0 BUGFIX     reproducer          → failing line + why        references/bugfix.md
1 PLAN       analyst / architect / designer → written plan  references/plan-implement.md
2 IMPLEMENT  backend / frontend implementer (SDD) → green   references/plan-implement.md
3 E2E        ask: human or e2e-tester → real flow verified  references/e2e.md
3b LOCK-IN   backend-implementer → tests for confirmed flow   references/e2e.md
4 REVIEW     reviewer (+ security) → findings resolved      references/review.md
5 DOCS       ask, then docs-writer → docs updated or skipped references/docs.md
6 COMMIT     committer           → grouped commits approved  references/ship.md
7 PUSH       ask: PR or direct push, pick targets → landed  references/ship.md
8 DEPLOY     ask, devops runbook → deployed or skipped       references/deploy.md
9 TICKET     ticket-writer       → ticket logged (ask first) references/ship.md
```

## Staff — who fills each role

Resolve a role to an agent, first match wins:

1. `Staff` section of `.claude/vibe-profile.md` (this project)
2. `vibe-staff.md` in the user config dir (`$CLAUDE_CONFIG_DIR`, else `~/.claude/`)
3. the plugin's bundled team — the Default column below (`vibe-workflow:<agent>`)
4. the Fallback column, when the bundled agent is not available either

Use a mapped agent only if it appears in your available agent list; otherwise fall to the next source.
Resolve a role when its stage starts, not up front. Always pass `model:` — it overrides the agent's
pinned model, so the stage's model choice holds whoever fills the role.

| Role | When | Model | Default (bundled) | Fallback |
|---|---|---|---|---|
| reproducer | stage 0: reproduce, name the failing line; writes no code | sonnet | `mei-qa-tester` | this session |
| analyst | stage 1, request vague | opus | `aina-business-analyst` | this session (brainstorming) |
| architect | stage 1, new boundary / structure | opus | `farid-technical-architect` | this session |
| designer | stage 1, a screen or flow changes | opus | `lina-ui-ux-designer` | this session |
| backend-implementer | stage 2, server-side task, with its tests; stage 3b: lock-in and regression tests | by task tier | `kai-backend-dev` | SDD's implementer |
| frontend-implementer | stage 2, UI task | by task tier | `zara-frontend-dev` | SDD's implementer |
| e2e-tester | stage 3: automated run if the human picks it, else writes the steps; stage 3b: runs the new tests. Never writes test code | sonnet | `mei-qa-tester` | this session |
| reviewer | stage 4 | opus | `daniel-code-reviewer` | `code-reviewer` |
| security | stage 4, diff touches auth, money, secrets or user data | opus | `amir-security` | skip — reviewer covers it |
| docs-writer | stage 5, if the human says yes | sonnet | `nadia-tech-writer` | this session |
| committer | stage 6 | sonnet | `group-committer` | — |
| devops | stage 7 CI fails; stage 8 runbook, and deploys if the human picks it | sonnet | `omar-devops` | this session |
| ticket-writer | stage 9 | haiku | `nura-ticket-writer` | this session with the tracker's skill |

Bundled names carry the plugin prefix when dispatched: `vibe-workflow:kai-backend-dev`. A name in a
staff file may be written with or without it.

Name who is taking a stage in one line ("Daniel is reviewing"). The staff agent replaces only the
doer; the stage's exit condition, scope lock and human gate still apply.

**Load only the reference for the stage you are in**, when you enter it. Do not read the others.
Answering "what's next" needs only this file.

**E2E sits before review** because E2E failures change the diff; review reads the *final* diff with
the E2E bug log as input. Exception: a one- or two-file bugfix where E2E is a single click.

**Stages run on by themselves; only gates stop.** When a stage meets its exit condition, go
straight into the next one and say so in one line ("Plan approved — Kai is building"). Do not wait
for "continue". Exit conditions are observable; "feels done" is not one.

Stop and wait for the human only at a **gate**:

| Gate | Where |
|---|---|
| Approve the plan before any code (menu) — feature plans and bugfix plans alike | end of stages 0 and 1 |
| Who runs E2E (menu); the human walking the flow, if they test | stage 3 |
| A test or review finding to dispute or defer, or anything outside the agreed scope | stages 3b, 4 |
| Write docs or skip (menu) | stage 5 |
| Commit plan ("proceed") | stage 6 |
| PR or direct push, which branches (menu) | stage 7 |
| Deploy, which servers (menu) | stage 8 |
| Ticket or skip (menu) | stage 9 |
| Any time: a decision only the human can make, money or real users touched, or stuck after the fix loop | — |

Everything else runs without asking: implement into E2E, a passing
automated E2E run into lock-in tests, lock-in into review, review fixes and their re-review, and the
fix loops in between. The human can say "stop" or "pause" at any point; then wait.

**Hand-offs run through gates too.** No gate between two agents: the next one picks up the hand-off
at once. A gate between them: the hand-off waits, the gate menu shows its summary, and on approval
the next agent picks it up (the human's choices, such as targets or servers, go into the entry).
"Change" sends it back to the agent who wrote it, with the human's notes.

## Step 0 — project facts

Read the first that exists: `.claude/vibe-profile.md`, then `CLAUDE.md` / `AGENTS.md`. If neither
covers what the current stage needs, read `references/profile.md` for how to derive it. Never assume
a framework from the last repo. One question if a needed fact cannot be derived — do not guess, do
not stall other work.

## Which stage am I in?

| Signal | Stage |
|---|---|
| Bug reported, cause unknown | 0 |
| No plan file, or the plan is a conversation | 1 |
| Plan exists, tests red or unwritten | 2 |
| Tests green, never exercised for real | 3 |
| Flow verified, `draft` tasks or E2E bugs have no tests | 3b |
| Flow verified and tests locked in, nobody has read the diff | 4 |
| Review clean, docs not asked about | 5 — ask, do not write |
| Docs done or skipped, `git status` dirty | 6 |
| Committed, not pushed | 7 |
| Pushed, deploy not asked about | 8 — ask, do not deploy |
| Deployed or skipped, no ticket | 9 — ask, do not create |

When the human asks "what's next": name the stage, then its next single action. Not at a gate: do it.

## Rules that hold across every stage

- **Protected branches** (profile list, plus `main`/`master` always): never commit on them; work on a
  branch. Landing on one happens only in stage 7, through its PR / direct-push menu. Outside that
  menu, "push to <protected>" means open the PR.
- **Scope is the human's to widen.** "Fix X only" survives review findings, tempting refactors and
  adjacent bugs. Park them under `Parked` in the feature file; do not fix them.
- **Stay inside the feature's module** unless the human approves crossing out (shared table, another
  team's service, common utility).
- **Feature file** `.claude/features/<branch>.md` is the branch's memory: plan, decisions,
  deviations, E2E bug log, resolution. Update as you go, not at the end.
- **Team flow** (who owns each stage, who hands to whom): `references/team-flow.md`. It is the same
  for every project; never copy it into a project's profile.
- **Agents hand off through the feature file.** Every staffed agent ends its work by adding an entry
  under `## Hand-offs`: `### <from> → <to> (stage N)` with **Done** (what exists now), **Needs** (what
  the next agent must do or decide), **Changed** (anything that differs from the plan or the last
  hand-off). Every agent starts by reading the entries addressed to it. Each dispatch brief says who
  the hand-off goes to. Typical pairs: designer → frontend, frontend ⇄ backend (stage 2 order),
  e2e-tester → implementer (bugs), security → reviewer, reviewer → implementer (findings),
  implementer → reviewer (fixes), committer → devops, devops → ticket-writer.
- **All code execution goes through superpowers:subagent-driven-development**, with `model:` passed
  explicitly on every dispatch. Implementer commits stay local; nothing is pushed before stage 7.
- **Ticket stage never runs unasked.** Stage 9 opens with a skip/create menu. Approval of stage 8 is not approval of stage 9.
- **Deploy never runs unasked.** Stage 8 opens with a skip / I deploy / devops deploys menu; production needs its own explicit pick every time.
- **Docs stage never runs unasked.** Stage 5 opens with a skip/write menu; skip goes straight to stage 6.
- **Reproduce before fixing.** Displayed error text is rarely the real error.
- **Green suite ≠ working feature.** Never skip stage 3 because tests pass.
- **Test settled logic first, draft shape last.** `settled` tasks: TDD in stage 2. `draft` tasks:
  tests in stage 3b, after the human confirms the flow. Every E2E bug gets a regression test.
- **Stage 3 starts with a question:** the human tests, or the e2e-tester automates. Ask every time.
