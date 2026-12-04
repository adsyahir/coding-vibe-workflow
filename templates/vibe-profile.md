# Vibe profile

Copy to `.claude/vibe-profile.md` in a project and fill it in. The workflow skill reads this instead
of guessing. Delete any line you don't need — a missing fact is derived or asked for, a *wrong* one
is followed silently, so leave it out rather than leaving it stale.

## Stack

- **Language / runtime:**
- **Framework:**
- **Package manager:**

## Commands

- **Test:**
- **Test (single file):**
- **Lint:**
- **Format:**
- **Build:**
- **Dev server:**

## Branches

- **Default branch:**
- **Protected (never committed on; stage 7 asks PR or direct push):**
- **Feature branch naming:**
- **Branch these are cut from:**

## Commits

- **Message style:** (paste two real examples from `git log`)
- **Trailers:** none / which ones
- **Squash on merge?**

## Persistence and environment

- **Schema changes applied by:**
- **Any migration path the default command does NOT pick up:**
- **Secondary stores that drift independently** (audit DB, replica, search index, cache):
- **Seed / reference data a fresh environment lacks:**
- **How to introspect live schema or config:**

## Deploy

- **Servers** (one line each: `name · ssh alias · app path · deploy command`, add `· production` where
  it applies; aliases live in `~/.ssh/config`, never keys or passwords here):
  - 
- **Ships from** (target branch, tag, release):
- **Health check after deploy:**
- **Rollback:**

## Review

- **Reviewer agent or command:**
- **Anything the reviewer should treat as out of scope:**

## Staff

Overrides the user-level `vibe-staff.md` for this project only. Roles: reproducer, analyst,
architect, designer, backend-implementer, frontend-implementer, e2e-tester, reviewer, security,
committer, devops, ticket-writer. Leave a role out to use the default.

- **reviewer:**

## Tracker

- **System:** Jira / Linear / GitHub Issues / Aztra / none
- **Project key or id:**
- **Default assignee:**
- **Anything gated** (e.g. a status that requires logged time first):

## Repo layout

- **Single repo / monorepo / sibling repos:**
- **If several, which ones and where:**
- **Dependency order between them:**

## Local rules

Anything a newcomer would get wrong. One line each.

-
