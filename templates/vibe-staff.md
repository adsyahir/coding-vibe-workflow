# Vibe staff

Optional. The plugin's bundled team already fills every role. Copy to `vibe-staff.md` in your user
config dir (`~/.claude/`) only to put a different agent on a role. One line per role:
`- **role:** agent-name`. Leave a role out, or name an agent that is not installed, and the bundled
team member takes it. A project's `.claude/vibe-profile.md` `Staff` section
overrides this file.

- **reproducer:**             <!-- stage 0: reproduce the bug, name the failing line; no code -->
- **analyst:**                <!-- stage 1: vague request into a spec -->
- **architect:**              <!-- stage 1: structure and trade-offs -->
- **designer:**               <!-- stage 1: screens and flows -->
- **backend-implementer:**    <!-- stage 2: server-side tasks and their tests · stage 3b: lock-in tests -->
- **frontend-implementer:**   <!-- stage 2: UI tasks -->
- **e2e-tester:**             <!-- stage 3: E2E steps or automated run · stage 3b: runs the tests; writes no code -->
- **reviewer:**               <!-- stage 4: whole-branch review -->
- **security:**               <!-- stage 4: when auth, money, secrets or user data change -->
- **docs-writer:**            <!-- stage 5: README, guides, release notes, only when asked -->
- **committer:**              <!-- stage 6: grouped commits -->
- **devops:**                 <!-- stage 7: CI failures · stage 8: deploy runbook and deploy -->
- **ticket-writer:**          <!-- stage 9: ticket, only when asked -->
