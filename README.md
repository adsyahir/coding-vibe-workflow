# vibe-workflow

A staged feature workflow for Claude Code, with a human gate at every stage boundary.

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
| `agents/code-reviewer.md` | Read-only review; learns the project's conventions before judging |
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

## Your own staff per stage

Each stage names a **role** (reviewer, backend-implementer, ticket-writer…). Map roles to your own
agents in `vibe-staff.md` in your user config dir (`~/.claude/`), or per project in the profile's
`Staff` section. `templates/vibe-staff.md` lists every role. An agent that is not installed falls
back to the plugin's default, so the plugin still works on a machine without your agents.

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
