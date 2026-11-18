# Stages 5–7 — Commit, push, ticket

## Stage 5 — Group commit

Stage 2 left local per-task SDD commits. Ask the human once: **keep** them as-is, or **regroup**.

Regroup only if none of them is pushed (`git log @{u}..HEAD` lists them all, or there is no
upstream). Then `git reset --soft $(git merge-base <default> HEAD)` turns them back into staged
changes — no work is lost — and the **group-committer** agent (sonnet) groups by repo and logical
boundary, mirrors the `git log` convention, shows a plan, and waits for explicit approval.

Keep: only uncommitted review fixes remain; group-committer commits those.

**Exit:** commits exist, human approved the grouping, nothing on a protected branch.

## Stage 6 — Push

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

**Exit:** branch pushed, PR open against every target, feature file Resolution section has real SHAs
and PR numbers.

## Stage 7 — Ticket (ask first, always)

Ask whether to create a ticket in the profile's tracker (Jira, Linear, GitHub Issues, Aztra, none) and
wait for an explicit yes. On yes, batch remaining choices (project, assignee, parent, status, time)
into **one** prompt. Body from the feature file: problem, root cause, PR links, deploy steps.

**Exit:** ticket URL reported, or the human declined.
