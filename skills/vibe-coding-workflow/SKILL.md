---
name: vibe-coding-workflow
description: Use when starting a feature, fixing a reported bug, picking up a branch, or asking "what's next" on in-flight work. Also use when the user names a stage — plan, implement, test the flow, review, commit, push, ticket — or asks which model or agent to use for a stage.
---

# Vibe Coding Workflow

Seven stages, each with an owner and an exit condition, so no stage silently absorbs another's job.

```
0 BUGFIX     diagnose first   → failing line + why       references/bugfix.md
1 PLAN       strong model     → written plan             references/plan-implement.md
2 IMPLEMENT  SDD subagents    → code + tests green       references/plan-implement.md
3 E2E        the human        → real flow verified       references/e2e.md
4 REVIEW     opus reviewer    → findings resolved        references/review.md
5 COMMIT     group-committer  → grouped commits approved references/ship.md
6 PUSH       you + human      → branch pushed, PR open   references/ship.md
7 TICKET     tracker skill    → ticket logged (ask first) references/ship.md
```

**Load only the reference for the stage you are in**, when you enter it. Do not read the others.
Answering "what's next" needs only this file.

**E2E sits before review** because E2E failures change the diff; review reads the *final* diff with
the E2E bug log as input. Exception: a one- or two-file bugfix where E2E is a single click.

**The human moves the pipeline.** Never advance a stage on your own authority. Exit conditions are
observable; "feels done" is not one.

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
| Flow verified, nobody has read the diff | 4 |
| Review clean, `git status` dirty | 5 |
| Committed, not pushed | 6 |
| Pushed, PRs open, no ticket | 7 — ask, do not create |

When the human asks "what's next": name the stage, then its next single action.

## Rules that hold across every stage

- **Protected branches** (profile list, plus `main`/`master` always): never commit, never push.
  Branch first; PR only. "Push to <protected>" means open the PR.
- **Scope is the human's to widen.** "Fix X only" survives review findings, tempting refactors and
  adjacent bugs. Park them under `Parked` in the feature file; do not fix them.
- **Stay inside the feature's module** unless the human approves crossing out (shared table, another
  team's service, common utility).
- **Feature file** `.claude/features/<branch>.md` is the branch's memory: plan, decisions,
  deviations, E2E bug log, resolution. Update as you go, not at the end.
- **All code execution goes through superpowers:subagent-driven-development**, with `model:` passed
  explicitly on every dispatch. Implementer commits stay local; nothing is pushed before stage 6.
- **Ticket stage never runs unasked.** Approval of stage 6 is not approval of stage 7.
- **Reproduce before fixing.** Displayed error text is rarely the real error.
- **Green suite ≠ working feature.** Never skip stage 3 because tests pass.
