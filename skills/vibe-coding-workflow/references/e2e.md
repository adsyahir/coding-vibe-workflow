# Stage 3 — End-to-end (the human drives)

**REQUIRED SUB-SKILL: guided-e2e-testing.** One step at a time, each citing `file:line`. Log every
bug in the feature file — that log feeds stages 4 and 5.

**Before step 1, verify the environment matches what the code assumes.** Drift surfaces as a generic
error, not a stack trace. Check dependencies exist via whatever the stack allows: schema
introspection, config dump, health endpoint, `--dry-run`. Two drift patterns in any stack:

- **Setup step the default command skips** — non-default migration directory, separate service,
  manual runbook step. Confirm it ran.
- **Secondary store drifting from the primary** — audit DB, read replica, search index, cache
  schema. A change guarded by an existence check is silently skipped there, then every write throws.

**Exit:** the human walked the real flow and says it works.
