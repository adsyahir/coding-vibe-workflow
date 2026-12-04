#!/usr/bin/env python3
"""Write the vibe workflow as OpenBot workflow files (Workflows -> All workflows -> Import workflow).

Usage: python3 scripts/openbot-workflow.py
Writes ~/Downloads/Vibe feature.openbot-workflow.json.

Agent steps name the team as imported by scripts/openbot-export.py (Vibe Lead, Kai, Zara, ...).
OpenBot matches them by name on import; a name it cannot match is left for you to pick.

The chain is straight on purpose: an approval that is rejected ends the run, and joins after a
yes/no branch are avoided. Optional stages (security, docs, ticket) decide inside their own step
from the Options line of the request. Agents pass work through '## Hand-offs' in the feature file:
each step reads the notes addressed to it and leaves one for the next agent.
"""
import json
import os

MIN_APP_VERSION = "0.82.0"
TITLE = "Vibe feature"

REQUEST = """Feature request (edit before each run):
<describe the feature or the bug here>

Project folder: <path, e.g. ~/Desktop/Herd/my-app>
Options: docs=no, ticket=no, deploy=no"""

RULES = ("Follow the vibe-coding-workflow skill and the project's CLAUDE.md and .claude/vibe-profile.md. "
         "Work in the project folder named in the request. Never push, deploy or create a ticket unless this "
         "step's task says the human approved it. ")


def handoff(me, to):
    """Every agent reads the notes left for it and leaves one for the next agent."""
    return (RULES + f"First read the entries addressed to {me} under '## Hand-offs' in the feature file. "
            f"Last, add '### {me} -> {to}' there with Done (what exists now), Needs (what {to} must do) "
            f"and Changed (anything that differs from the plan). Reply in at most 8 lines, starting with "
            f"'{me} -> {to}:'.")


def agent(key, name, step, task, to):
    return (key, "agent", name, {"stepName": step, "task": task + " " + handoff(name, to)})


def gate(key, step, question):
    return (key, "approval", None, {"stepName": step, "question": question})


# One build sequence covers both orders; the plan's build order tells each box what to do.
BUILD = [
    agent("build-api", "Kai", "2a Backend first (api-first)",
          "Stage 2. Read the plan's build order. api-first: build the plan's backend tasks with tests (TDD for "
          "settled tasks); your hand-off is the contract: each endpoint's method, path, request, response and "
          "error codes. ui-first or frontend-only: change nothing and write 'Waiting for Zara'.", "Zara"),
    agent("build-ui", "Zara", "2b Frontend",
          "Stage 2. Build the plan's frontend tasks. api-first: build against Kai's contract. ui-first: use "
          "mock data. In your hand-off, under Needs, list every endpoint the screens need that does not exist "
          "yet: method, path, fields read, fields sent, errors shown. Nothing missing: 'Needs: nothing'.",
          "Kai"),
    agent("build-api-2", "Kai", "2c Backend (Zara's needs)",
          "Stage 2. Build what Zara's hand-off lists under Needs, with tests; ui-first this is the whole "
          "backend. List anything that differs from what she asked (renamed fields, extra errors) and why. "
          "Nothing needed: write 'No backend changes'.", "Zara"),
    agent("build-finish", "Zara", "2d Frontend finish",
          "Stage 2. Swap any mock data for Kai's real API, apply his changes, run the type check and tests. "
          "Nothing left: write 'Nothing to finish'.", "Mei"),
]


def steps():
    return [
        ("trigger", "trigger", None, {"trigger": "manual"}),
        ("request", "prompt", None, {"text": REQUEST}),
        agent("plan", "Vibe Lead", "1 Plan",
              f"Stage 1. The request is the run's input when it was started from a chat (run_workflow input); "
              f"otherwise the Prompt box. Write the plan for the request into .claude/features/<branch>.md on a new feature "
              f"branch. Pick the build order and write it at the top: ui-first (screens drive the data), "
              f"api-first (logic drives it), backend-only or frontend-only. Tasks tagged backend/frontend, cheap/standard/capable and "
              f"settled/draft; files to touch; risks. Bugs: diagnose first (stage 0), then a one-task fix "
              f"plan. No code yet.", "Kai and Zara"),
        gate("plan-ok", "Plan gate",
             "Approve this plan and start building? Reject ends the run; change the request and run again."),
        *BUILD,
        agent("e2e", "Mei", "3 E2E",
              "Stage 3. Drive the real running app through the planned flow: happy path, each error path, "
              "unauthorised user. Record pass/fail per step and every bug in the feature file, each bug "
              "with its owner (Kai for backend, Zara for frontend). Do not fix production code.",
              "Kai and Zara"),
        agent("e2e-fix-api", "Kai", "3 E2E fixes (backend)",
              "Fix the E2E bugs Mei gave to Kai, each with a regression test. None: reply 'No backend bugs'.",
              "Zara"),
        agent("e2e-fix-ui", "Zara", "3 E2E fixes (frontend)",
              "Fix the E2E bugs Mei gave to Zara, using Kai's fixes. None: reply 'No frontend bugs'.", "Mei"),
        agent("e2e-retest", "Mei", "3 E2E re-test",
              "Re-run only the steps that failed, against the fixes in the hand-offs. Nothing failed: reply "
              "'All steps passed first time'.", "the human"),
        gate("e2e-ok", "E2E gate",
             "Mei's E2E report is above. Walk the flow yourself first if you want. Approve to continue to "
             "tests and review; reject ends the run."),
        agent("lockin", "Mei", "3b Lock-in tests",
              "Stage 3b. Write feature tests for every draft task's confirmed behaviour and one regression "
              "test per E2E bug. Run the full suite. A test that fails against approved code: report it, do "
              "not change code.", "Amir"),
        agent("security", "Amir", "4 Security",
              "Stage 4 security check. Only if the branch diff touches auth, permissions, money, secrets or "
              "user data: review it and list findings with the attack, each with its owner (Kai or Zara). "
              "Otherwise write 'No security-sensitive changes'. Read-only.", "Daniel"),
        agent("review", "Daniel", "4 Review",
              "Stage 4. Review the whole branch diff against the plan and the project's rules, and merge "
              "Amir's findings into your list. Each finding: file:line, the fix, owner (Kai or Zara). Or "
              "say 'Clean'. Read-only.", "Kai and Zara"),
        agent("fix-api", "Kai", "4 Fixes (backend)",
              "Fix the in-scope findings owned by Kai; park out-of-scope ones under Parked. In your "
              "hand-off mark each finding fixed, disputed (why) or parked. None: reply 'Nothing to fix'. "
              "Run the tests.", "Zara"),
        agent("fix-ui", "Zara", "4 Fixes (frontend)",
              "Fix the in-scope findings owned by Zara, the same way. None: reply 'Nothing to fix'. Run the "
              "type check.", "Daniel"),
        agent("rereview", "Daniel", "4 Re-review",
              "Re-review only the findings Kai and Zara marked fixed or disputed. Say 'Clean' or list what "
              "is still wrong. Read-only.", "Nadia"),
        agent("docs", "Nadia", "5 Docs",
              "Stage 5. Only if the request's Options say docs=yes: update the docs this change affects, "
              "existing docs first. Otherwise write 'Docs skipped'.", "Group Committer"),
        gate("commit-ok", "Commit gate",
             "Review is done and Nadia's hand-off is above. Approve: Group Committer commits on the feature "
             "branch. Reject ends the run with nothing committed."),
        agent("commit", "Group Committer", "6 Commit",
              "Stage 6. The human approved committing. Group the changes into logical commits on the feature "
              "branch, matching the git log style. Never commit on a protected branch. Never push. List the "
              "commits in your hand-off.", "Vibe Lead"),
        gate("push-ok", "Push gate",
             "The commits are in the hand-off above. Approve: Vibe Lead pushes the feature branch and opens a "
             "PR into the default branch (never a direct push). Reject ends the run; commits stay local."),
        agent("push", "Vibe Lead", "7 Push",
              "Stage 7. The human approved: push the feature branch and open a PR into the default branch. "
              "Never push a protected branch directly, never force-push. No gh CLI: give the compare URL in "
              "your hand-off.", "Nura"),
        agent("ticket", "Nura", "9 Ticket",
              "Stage 9. Only if the request's Options say ticket=yes: draft the ticket from the feature file "
              "and its hand-offs and show the draft; do not create it until the human confirms in your chat. "
              "Otherwise write 'Ticket skipped'.", "Omar"),
        gate("deploy-ok", "Deploy gate",
             "Deploy now? Only approve if the request says deploy=yes and the PR is merged. Approve: Omar "
             "writes the runbook and deploys to non-production first. Reject ends the run without deploying."),
        agent("deploy", "Omar", "8 Deploy",
              "Stage 8. The human approved a deploy. Write the runbook (steps, check, rollback) from the "
              "profile's Deploy section, deploy to non-production servers first, stop at the first failure, "
              "never roll back without asking. Never deploy to production unless the request names "
              "production. Your hand-off records what was deployed where.", "the human"),
    ]


def build():
    all_steps = steps()
    chain = [k for k, *_ in all_steps if k != "request"]  # straight line; the request feeds the plan
    refs, ref_keys, nodes = {}, {}, []
    for key, kind, agent_name, fields in all_steps:
        fields = dict(fields)
        if kind == "agent":
            if agent_name not in ref_keys:
                ref_keys[agent_name] = f"agent-{len(ref_keys) + 1}"
                refs[ref_keys[agent_name]] = {"kind": "agent", "name": agent_name}
            fields["agentId"] = ref_keys[agent_name]
        col = chain.index(key) if key in chain else 0
        row = 0 if key in chain else 1
        node = {"id": key, "kind": kind, "at": {"x": 80 + col * 360, "y": 120 + row * 320}, "fields": fields}
        if kind in ("agent", "prompt", "approval"):
            node["size"] = {"width": 300, "height": 220}
        nodes.append(node)
    pairs = list(zip(chain, chain[1:])) + [("request", "plan")]
    edges = [{"id": f"e{i + 1}", "from": a, "to": b, "type": "text"} for i, (a, b) in enumerate(pairs)]
    return {
        "format": "openbot.workflow", "version": 1, "graphFormat": 1, "minAppVersion": MIN_APP_VERSION,
        "title": TITLE, "graph": {"nodes": nodes, "edges": edges, "strokes": []},
        "references": refs, "links": [], "assets": {},
    }


def check(f):
    """The checks OpenBot's importer runs (isWorkflowFileBody), so a bad file fails here, not there."""
    kinds = {"text", "prompt", "asset", "llm", "agent", "image", "trigger", "condition", "approval", "output",
             "note", "shape"}
    g = f["graph"]
    assert set(f) == {"format", "version", "graphFormat", "minAppVersion", "title", "graph", "references",
                      "links", "assets"}
    assert 0 < len(f["title"]) <= 160 and len(g["nodes"]) <= 200 and len(g["edges"]) <= 400
    ids = [n["id"] for n in g["nodes"]]
    assert len(ids) == len(set(ids))
    for n in g["nodes"]:
        assert set(n) <= {"id", "kind", "at", "size", "locked", "fields", "schedule"} and n["kind"] in kinds
        assert 0 < len(n["id"]) <= 128 and all(abs(v) <= 1e6 for v in n["at"].values())
        assert len(n["fields"]) <= 32 and all(len(str(v)) <= 20000 for v in n["fields"].values())
        if n["kind"] == "agent":
            assert f["references"][n["fields"]["agentId"]]["kind"] == "agent"
    for e in g["edges"]:
        assert set(e) <= {"id", "from", "to", "type", "branch"} and e["type"] in {"text", "image", "file"}
        assert e["from"] in ids and e["to"] in ids and e["from"] != e["to"]
    assert len(json.dumps(g).encode()) <= 1048576


def main():
    f = build()
    check(f)
    path = os.path.expanduser(f"~/Downloads/{TITLE}.openbot-workflow.json")
    with open(path, "w") as out:
        json.dump(f, out, indent=2)
        out.write("\n")
    print(path)
    print(f"  {len(f['graph']['nodes'])} nodes, {len(f['graph']['edges'])} edges")


if __name__ == "__main__":
    main()
