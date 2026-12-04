# Stage 8 — Deploy (ask first, always)

Not every push ships now. Call the **AskUserQuestion** tool:

- question: "Deploy this work now?" · header: "Deploy" · multiSelect: false
- option 1: label "Skip deploy" · description "Not shipping yet; go to ticket"
- option 2: label "I deploy it myself" · description "<devops> writes the runbook, you run it"
- option 3: label "<devops> deploys it" · description "<devops> writes the runbook and runs it
  after you confirm the environment"

Put the staffed devops agent's name in place of `<devops>`; unstaffed, use "Claude". Wait for the
answer. No AskUserQuestion tool: ask the same options in plain text.

**Skip:** note `Deploy: skipped` in the feature file and go to stage 9.

## Runbook (options 2 and 3)

Dispatch **devops** (`model: sonnet`) with paths: the feature file, the branch diff, the profile's
`Deploy` section. It writes a `Deploy` section into the feature file and appends it to the PR body:
- what ships from where (merged target branch or tag, not the feature branch, unless the profile
  says otherwise)
- ordered steps: migrations, env or config changes, cache clear, queue restart, build
- the check that proves it worked (health endpoint, a page, a log line)
- rollback steps

Reply in at most 5 lines. Read the runbook before going on.

**Option 2:** hand the human the runbook path. Wait for them to say it is deployed, then run the
check if you can reach it.

**Option 3:** the devops agent needs SSH to the servers. Check the profile's `Deploy` → `Servers`
list first.

### No servers set up — set up with the human

List empty or missing: say so, then set it up together, one question at a time:
1. Which environments (staging, production, …)?
2. For each: the SSH host alias from `~/.ssh/config` (or `user@host`), the app path on the server,
   the deploy command, and whether it is production.
3. Key not set up yet: the human does that themselves (suggest `! ssh-copy-id <alias>`). Never ask
   for, read or store a password or private key.

Write one line per server into the profile's `Servers` list. Verify each:

```bash
ssh -o BatchMode=yes -o ConnectTimeout=10 <alias> 'cd <app path> && pwd'
```

A server that fails stays listed with `(unreachable)` and is not offered below. None reachable: fall
back to option 2.

### Servers set up — the human ticks targets

Call **AskUserQuestion** with `multiSelect: true` — question "Deploy to which servers?", header
"Servers", one option per reachable server: label the server name, description `alias · path`, and
"PRODUCTION" at the start of the description for production servers. Over 4 servers: one question per
group (e.g. staging, production), up to 4 questions in the one call. Nothing ticked means skip.

Only ticked servers get deployed — a server is never added because it looks related. Dispatch
**devops** (`model: sonnet`) to run the runbook on each ticked server in turn, non-production first,
and stop at the first failed step on any server — remaining servers wait. Report server, step,
output and whether rollback is needed. Never roll back without asking.

**Exit:** deployed to every ticked server and each check passes, or the human chose skip. Record servers, time and
commit SHA in the feature file's Resolution section.
