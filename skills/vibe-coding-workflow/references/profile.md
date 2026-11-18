# Deriving project facts

Read this only when neither `.claude/vibe-profile.md` nor `CLAUDE.md` / `AGENTS.md` covers a fact the
current stage needs. Derive only what the current stage needs.

| Fact | Derive it with | Ask if |
|---|---|---|
| Commit message style | `git log --oneline -15` | the log is empty or inconsistent |
| Protected branches | `git branch -r`, repo settings | more than one long-lived branch exists |
| Test command | `package.json` scripts · `composer.json` scripts · `Makefile` · `pyproject.toml` · `go.mod` · `Cargo.toml` · CI config | nothing is discoverable |
| Lint / format command | same files | — |
| How schema or config changes are applied | migration dir, `docker-compose`, infra files | the feature touches persistence |
| Issue tracker | existing branch names, PR template | stage 7 is reached and none is declared |
| Where feature notes live | `.claude/features/` by default | — |

Suggest the human copy `templates/vibe-profile.md` to `.claude/vibe-profile.md` so the next session
skips this.
