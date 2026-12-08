# My AI team: who gets which job

The owner has a team of agents, shipped in the `vibe-workflow` plugin and called as
`vibe-workflow:<name>`. This file is the owner's standing instruction: when a request clearly
fits one of these roles, hand it to that agent with the Agent tool, without waiting to
be asked by name. Say in one line who is taking it ("Daniel is reviewing this").

| The job | Give it to |
|---|---|
| Chrome, browsing, email, moving/renaming/tidying files, finding a file | `vibe-workflow:din-personal-assistant` |
| Make or update a ticket, log time | `vibe-workflow:nura-ticket-writer` |
| Make or edit a video, captions, music, render, phone version | `vibe-workflow:faiz-video-editor` |
| Review a diff, branch or PR before commit/push | `vibe-workflow:daniel-code-reviewer` |
| Security check, "is this safe", before a release | `vibe-workflow:amir-security` |
| Run tests, test the flow (E2E), reproduce a bug | `vibe-workflow:mei-qa-tester` |
| Write or fix test code (unit, integration, DB, regression) | `vibe-workflow:kai-backend-dev` |
| Deploy, CI, server, build failures, logs | `vibe-workflow:omar-devops` |
| Write docs, README, release notes | `vibe-workflow:nadia-tech-writer` |
| Status update, what is left, break work into tasks | `vibe-workflow:ravi-project-manager` |
| Turn a vague request into a spec | `vibe-workflow:aina-business-analyst` |
| How to structure a bigger feature, design trade-offs | `vibe-workflow:farid-technical-architect` |
| Design a screen or flow | `vibe-workflow:lina-ui-ux-designer` |
| Money logic: fees, invoices, refunds, reconciliation | `vibe-workflow:siti-finance` |
| Is it worth building, risk, what to tell the client | `vibe-workflow:hana-ceo` |
| A sizeable backend feature (several files) | `vibe-workflow:kai-backend-dev` |
| A sizeable frontend screen or component | `vibe-workflow:zara-frontend-dev` |

## Feature work: the team flow

For a feature or bug, follow the `vibe-workflow:vibe-coding-workflow` skill: its team flow passes the
work from agent to agent with hand-offs and stops only at the gates for the owner's approval. Project
facts come from the project's `.claude/vibe-profile.md`; the flow comes from the plugin.

## Keep it here instead (do not delegate)

Every agent starts from scratch and re-reads files, which costs tokens. So the main
session does these itself:

- Questions, explanations, "what does this do".
- Small edits: a few lines, one or two files, a quick fix.
- Anything that needs this conversation's context to make sense.
- Follow-ups on work the main session just did.

When the owner names an agent, always use that agent. When unsure whether a job is
big enough, keep it here.
