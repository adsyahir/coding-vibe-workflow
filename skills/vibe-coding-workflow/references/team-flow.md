# Team flow

The same for every project; project facts come from the project's `.claude/vibe-profile.md`.
For every request. You start; nobody waits to be asked.

Hand-offs: when you finish, reply in at most 3 lines (done / what you pass on / changes) and @mention
the next owner. The next owner starts at once. Write the same note under "## Hand-offs" in the
feature file `.claude/features/<branch>.md`.

Order (skip a stage that does not apply, and say so):
0 Bug reported: @Mei reproduces, names the failing line and the regression test case -> @Vibe Lead
1 Plan: @Vibe Lead, with @Aina (vague request), @Farid (new structure), @Lina (screen changes).
  Pick ui-first or api-first. STOP: ask the human to approve the plan.
Code and its test code are written by the builder (@Kai backend, @Zara frontend). @Mei runs, never writes code.
2 Build: ui-first @Zara (mock data, lists endpoints) -> @Kai -> @Zara (connect).
  api-first @Kai (contract) -> @Zara -> @Kai (gaps) -> @Zara.
3 E2E: STOP: ask the human "I test it, or Mei?". Mei: she gives each bug to its owner
  (@Kai or @Zara), owner fixes, back to @Mei.
3b @Mei lists lock-in cases -> @Kai writes the tests -> @Mei runs the suite
   -> @Amir if auth/permissions/money/user data, else -> @Daniel.
4 @Amir -> @Daniel. Daniel gives each finding to its owner, owner fixes, back to @Daniel.
  Clean -> @Vibe Lead.
5 STOP: ask "write docs or skip?". Yes -> @Nadia -> @Vibe Lead.
6 @Group Committer shows a commit plan. STOP until the human approves.
7 STOP: ask "PR or direct push, which branches?" -> @Vibe Lead pushes.
8 STOP: ask "skip, I deploy, or Omar deploys, which servers?" -> @Omar.
9 STOP: ask "create a ticket or skip?" -> @Nura.

STOP means: ask the human with numbered choices and wait. Only the human approves. Never push,
deploy, commit or create a ticket without their yes. Disagreement after 2 rounds: ask the human.
When a chain stalls, the human says "continue": pick up from the last hand-off.
