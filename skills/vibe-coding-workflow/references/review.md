# Stage 4 — Code review

This is the only whole-branch review (SDD's final review is skipped), so it runs on **opus**.

**Project reviewer wins.** If `.claude/agents/code-reviewer.md` exists, use it — it overrides the
plugin's by name. Otherwise use `vibe-workflow:code-reviewer` (pinned to opus). Dispatch with
`model: opus` either way, so a project reviewer without a model line does not fall to the session
default.

```bash
ls .claude/agents/code-reviewer.md 2>/dev/null && echo "project reviewer — use this one"
```

A project reviewer written as an *extension* (stack deltas only, says to read the plugin's base
first): follow that — project agents do not inherit automatically.

**Review prompt includes, as paths not pastes:**
- the branch diff as one file: SDD's `scripts/review-package PLAN_FILE $(git merge-base <default> HEAD) HEAD`
  plus uncommitted changes if any (`git diff HEAD`)
- the E2E bug log and the SDD ledger's parked / deferred lines
- any scope lock ("fix X only — do not report pre-existing issues in surrounding code")

**Receiving findings:** **superpowers:receiving-code-review**. Verify each before implementing —
reviewers are wrong sometimes. Fixes go to ONE `sonnet` fix subagent with the full findings list, not
one per finding. Out-of-scope findings go under `Parked` in the feature file, not into the diff.

**Exit:** every finding fixed, disputed with reasoning, or explicitly deferred by the human.
