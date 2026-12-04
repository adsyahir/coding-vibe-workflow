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

Push the **feature branch**, open a PR. **superpowers:finishing-a-development-branch** covers the
integration decision. A direct push to a protected branch happens only if the human asks for it again
after you have named it as a direct push — undoing one needs a force-push, which goes back to the
human.

**Diverged second target.** Before a PR into another target, measure:

```bash
git rev-list --left-right --count origin/<target>...origin/<source>
```

If the target is behind the source's base, merging drags every unmerged commit across. Cut a branch
**from the target**, cherry-pick onto it, PR that. `git diff origin/A origin/B -- <paths>` empty means
the cherry-pick is conflict-free.

CI or build fails on the PR: hand the failing job's log to the **devops** role if staffed; fixes
still go through a fix subagent and the human gate.

**Exit:** branch pushed, PR open against every target, feature file Resolution section has real SHAs
and PR numbers.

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
