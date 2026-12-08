# vibe-workflow

A staged feature workflow for Claude Code. Stages run on by themselves; it stops only at gates that need your decision (plan approval, who tests, docs, commit, push, deploy, ticket).

```
1 PLAN → 2 IMPLEMENT → 3 E2E → 4 REVIEW → 5 DOCS → 6 COMMIT → 7 PUSH → 8 DEPLOY → 9 TICKET
```

**Nothing in here is tied to a language or framework.** The skills hold the *process*; each project
supplies its own facts through `.claude/vibe-profile.md`. A repo is not Laravel because the last one
was — the workflow derives the test command, commit style and protected branches from the repo it is
actually in, and asks when it cannot.

## What's inside

| Path | What it does |
|---|---|
| `skills/vibe-coding-workflow/` | Core: stages, stage detection, global rules. Per-stage detail in `references/`, loaded only for the active stage |
| `skills/guided-e2e-testing/` | One step at a time, verified against the system between steps |
| `agents/` — the team | 16 named agents, the default staff for every stage (table below) |
| `hooks/routing.md` | Which job goes to which agent; loaded on every session start, so work routes to the team even outside the workflow |
| `agents/code-reviewer.md` | Generic read-only reviewer; fallback when the team reviewer is unavailable |
| `agents/group-committer.md` | Groups dirty trees into commits; shows a plan, waits for "proceed" |
| `templates/vibe-profile.md` | Per-project facts the skills read instead of guessing |
| `templates/vibe-staff.md` | Role-to-agent map, copied to your user config dir |

## Install

```
/plugin marketplace add <this-repo-url>
/plugin install vibe-workflow
```

Install at **user** scope so it applies to every project on the machine. On a second computer, run
the same two commands — the plugin travels as a git repo, which is the only thing that reliably
crosses machines. Nothing in `~/.claude` or `~/.claude-work` syncs by itself.

## Per project

```bash
mkdir -p .claude
cp <plugin>/templates/vibe-profile.md .claude/vibe-profile.md
```

Fill in what the project actually does and delete the rest. A missing fact gets derived or asked
for; a **stale** one gets followed silently, so leave a line out rather than leaving it wrong.

Feature notes live in `.claude/features/<branch>.md` — one branch, one file, written as you go.

## The team

Installing the plugin installs the team — no agent setup on a new machine. Each is called as
`vibe-workflow:<name>`.

| Agent | Role | Stage |
|---|---|---|
| `aina-business-analyst` | spec from a vague request | 1 |
| `farid-technical-architect` | structure and trade-offs | 1 |
| `lina-ui-ux-designer` | screens and flows | 1 |
| `kai-backend-dev` | backend implementation and its test code (incl. lock-in, regression tests) | 2, 3b |
| `zara-frontend-dev` | frontend implementation | 2 |
| `mei-qa-tester` | reproduce bugs, run E2E and test suites, design test cases (writes no code) | 0, 3, 3b |
| `daniel-code-reviewer` | whole-branch review | 4 |
| `amir-security` | security review on sensitive diffs | 4 |
| `nadia-tech-writer` | docs | 5 |
| `group-committer` | grouped commits | 6 |
| `omar-devops` | CI, deploy runbook and deploy | 7, 8 |
| `nura-ticket-writer` | ticket in the project's tracker | 9 |
| `hana-ceo`, `ravi-project-manager`, `siti-finance` | business call, status and task breakdown, money logic | outside the stages |
| `din-personal-assistant`, `faiz-video-editor` | browsing, email, files; videos | outside the stages |

Outside the workflow, `hooks/routing.md` (loaded by a SessionStart hook) hands matching jobs to the
team on its own — "review this" goes to Daniel, "deploy" to Omar — and keeps questions and small
edits in the main session. Edit that file to change the routing.

## Swapping in your own staff

Each stage names a **role** (reviewer, backend-implementer, ticket-writer…), filled by the team above
by default. To put a different agent on a role, map it in `vibe-staff.md` in your user config dir
(`~/.claude/`), or per project in the profile's `Staff` section. `templates/vibe-staff.md` lists every
role. An agent that is not installed falls through to the team, then to a generic fallback.

## Overriding an agent per project

A project can keep its own `.claude/agents/code-reviewer.md` with stack-specific rules. When the
reviewer role is staffed, the staffed reviewer still reviews and reads that file as its rubric, with
the project's rules ranked above its own. When it is not, the project definition wins over the
plugin's. Use that for anything too local to generalise — a framework's
layering rules, a house ORM convention — and let the plugin carry the rest.

## Dependencies

The workflow skill delegates to `superpowers:*` skills (brainstorming, writing-plans,
subagent-driven-development, test-driven-development, requesting-code-review,
receiving-code-review, systematic-debugging, verification-before-completion,
finishing-a-development-branch). Install superpowers too, or the stage instructions will name skills
that are not there.
