# Stages 6, 7, 9 — Commit, push, ticket (stage 8 is references/deploy.md)

## Stage 6 — Group commit

Stage 2 left local per-task SDD commits. Ask the human once: **keep** them as-is, or **regroup**.

Regroup only if none of them is pushed (`git log @{u}..HEAD` lists them all, or there is no
upstream). Then `git reset --soft $(git merge-base <default> HEAD)` turns them back into staged
changes — no work is lost — and the **committer** role (default `vibe-workflow:group-committer`, `model: sonnet`) groups by repo and logical
boundary, mirrors the `git log` convention, shows a plan, and waits for explicit approval.

Keep: only uncommitted review fixes remain; the committer commits those.

**Exit:** commits exist, human approved the grouping, nothing on a protected branch.

## Stage 7 — Push

Never push before asking. Two questions, in **one AskUserQuestion call**:

**1. How** — header "Push" · multiSelect: false
- "Open a PR (Recommended)" · "Push <branch>, open a PR into each target; review and merge on the
  host"
- "Direct push" · "Fast-forward each target to <branch> and push it. No PR, no review step; undoing
  it needs a force-push"

**2. Which target branches** — header "Targets" · **multiSelect: true**.

Before building the list, check what the project's remote actually has — never offer a branch from
memory or the profile alone:

```bash
git fetch --prune origin
git branch -r --sort=-committerdate          # what exists now
```

For each candidate `<t>`, read its state against `<branch>`:

```bash
git rev-list --left-right --count origin/<t>...<branch>   # "<t only> <branch only>"
```

| Result | State | Offer it? |
|---|---|---|
| `0 N` | behind by N — fast-forwards cleanly | yes |
| `M N`, both > 0 | diverged — has M commits this branch lacks | yes, description says "diverged: M commits not in <branch>" |
| `M 0` | already contains this work | no — report "already has it" |

Candidates, in order:
1. long-lived branches from the profile (default branch, protected list, "Branch these are cut
   from") **that exist on the remote**. A profile branch missing on the remote: not offered; tell the
   human the profile line is stale.
2. other remote branches, newest first, minus `HEAD`, the current branch and short-lived ones
   (`feat/`, `fix/`, `chore/` and the like)

Up to 4 options, most likely first (the branch this one was cut from leads); label is the branch
name, description its last commit date and its state from the table. A branch not listed: the human
types it under "Other" — run the same existence and state check before using it. Nothing picked:
ask again.

**Only one candidate:** skip the Targets question (a menu needs two choices). Name the target and
its state in the How question instead: "How should <branch> land on <target>?"

Wait for both answers. No AskUserQuestion tool: ask the same in plain text. Picking "Direct push"
with named targets is the explicit approval a direct push to a protected branch needs — for those
targets, this push only.

**Open a PR:** push the feature branch, open one PR per target (`gh pr create`, or the host's CLI).
No CLI: give the human one compare URL per target. **superpowers:finishing-a-development-branch**
covers the integration decision.

**Direct push:** fetch once, then per target in the order picked, fast-forward only:

```bash
git fetch origin
git checkout <target> && git pull --ff-only origin <target> \
  && git merge --ff-only <branch> && git push origin <target>
```

A target shown as **diverged** will refuse the fast-forward — say so before starting, and offer a
PR or rebase for it instead.

`--ff-only` refuses on a target: it has commits the branch lacks. Stop there — targets already
pushed stay pushed, the rest wait. Say which landed and which did not, then ask: rebase onto it,
cherry-pick (see below), or a PR for the rest. Never force-push, never create a merge commit unasked.
Return to `<branch>` when done. After a successful run, offer to delete the feature branch (local
and remote); do not delete it unasked.

**Diverged second target.** Before a PR or direct push into a second target, measure:

```bash
git rev-list --left-right --count origin/<target>...origin/<source>
```

If the target is behind the source's base, merging drags every unmerged commit across. Cut a branch
**from the target**, cherry-pick onto it, PR that. `git diff origin/A origin/B -- <paths>` empty means
the cherry-pick is conflict-free.

CI or build fails on the PR: hand the failing job's log to the **devops** role if staffed; fixes
still go through a fix subagent and the human gate.

**Exit:** every picked target has its PR open or is pushed directly; feature file Resolution section
has real SHAs and PR numbers (or `direct push` and the pushed SHA).

## Stage 9 — Ticket (ask first, always)

Never create a ticket unasked. Call the **AskUserQuestion** tool:

- question: "Create a ticket for this work in <tracker>?" · header: "Ticket" · multiSelect: false
- option 1: label "Skip ticket" · description "Finish here, nothing logged"
- option 2: label "<ticket-writer> creates it" · description "Ticket from the feature file: problem,
  root cause, PR links, deploy steps"

Fill `<tracker>` from the profile (Jira, Linear, GitHub Issues, Aztra); none declared, ask "in which
tracker". Put the staffed ticket-writer's name in option 2; unstaffed, use "Create ticket". Wait for
the answer. No AskUserQuestion tool: ask the same options in plain text.

**Skip:** note `Ticket: skipped` in the feature file. Done.

**Create:** ask the remaining choices (project, assignee, parent, status, time to log) in **one**
AskUserQuestion call, defaults from the profile, then dispatch the **ticket-writer**
(`model: haiku`) with the feature file path and those answers. Unstaffed: create it here with the
tracker's skill.

**Exit:** ticket URL reported, or the human declined.
