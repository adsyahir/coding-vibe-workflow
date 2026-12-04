# Stage 4 — Code review

This is the only whole-branch review (SDD's final review is skipped), so it runs on **opus**.

**Who reviews.** The staffed **reviewer** role reviews, and a project reviewer at
`.claude/agents/code-reviewer.md` joins as its rubric, not as a replacement: pass its path in the
review prompt and tell the reviewer its rules outrank the reviewer's general ones (same rank as the
project's `CLAUDE.md` and review spec). One review, not two.

Reviewer role unstaffed or not installed: the project reviewer runs the review itself, else
`vibe-workflow:code-reviewer`. Dispatch with `model: opus` every time, so a reviewer without a model
line does not fall to the session default.

**Security.** If the diff touches auth, permissions, money, secrets or user data and the **security**
role is staffed, dispatch it in parallel with the reviewer (same inputs, `model: opus`). Merge both
findings lists before receiving them.

```bash
ls .claude/agents/code-reviewer.md 2>/dev/null && echo "project reviewer — pass as rubric"
```

A project reviewer written as an *extension* that runs on its own (stack deltas only, says to read
the plugin's base first): follow that — project agents do not inherit automatically.

**Review prompt includes, as paths not pastes:**
- the project reviewer file, if any, as rubric
- the branch diff as one file: SDD's `scripts/review-package PLAN_FILE $(git merge-base <default> HEAD) HEAD`
  plus uncommitted changes if any (`git diff HEAD`)
- the E2E bug log and the SDD ledger's parked / deferred lines
- any scope lock ("fix X only — do not report pre-existing issues in surrounding code")

**Receiving findings:** **superpowers:receiving-code-review**. Verify each before implementing —
reviewers are wrong sometimes. The security role hands off to the reviewer, so the reviewer's list
already holds both. Fixes go to ONE `sonnet` fix subagent (the backend or frontend implementer the
findings belong to) with the full findings list, not one per finding; its hand-off back to the
reviewer lists each finding as fixed, disputed or parked, so the re-review checks only those. Out-of-scope findings go under `Parked` in the feature file, not into the diff.

**Exit:** every finding fixed, disputed with reasoning, or explicitly deferred by the human.
