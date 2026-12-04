# Stage 5 — Docs (ask first, always)

Not every feature needs docs. Before writing anything, call the **AskUserQuestion** tool:

- question: "Does this feature need docs?" · header: "Docs" · multiSelect: false
- option 1: label "Skip docs" · description "Go straight to commit"
- option 2: label "<docs-writer> writes them" · description "README, guide, API docs or release
  notes for what changed"

Put the staffed docs-writer's name in option 2; unstaffed, use "Write docs". Wait for the answer.
Never decide for the human. No AskUserQuestion tool: ask the same options in plain text.

**Skip:** note `Docs: skipped` in the feature file and go to stage 6.

**Write:** dispatch the **docs-writer** (`model: sonnet`) with paths, not pastes: the feature file,
the branch diff, existing docs. Brief it to update the docs that already exist for this area before
creating new ones, match their style, and reply in at most 5 lines with the files changed. Docs are
uncommitted changes; stage 6 groups them with the code.

**Exit:** docs written and the human has looked at them, or the human chose skip.
