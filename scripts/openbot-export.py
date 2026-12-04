#!/usr/bin/env python3
"""Export this plugin's agents and workflow skills as an OpenBot agent-import zip.

Usage: python3 scripts/openbot-export.py
Writes ~/Downloads/openbot-export-vibe-workflow-<date>.zip. In OpenBot open
Server settings -> Import -> Hermes Agent and choose that file.
"""
import datetime
import glob
import json
import os
import re
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_AGENTS = {"code-reviewer"}  # generic fallback reviewer; Daniel covers the role
WORKFLOW_SKILLS = ["vibe-coding-workflow", "guided-e2e-testing"]
# Skills the workflow itself names; the lead agent gets them.
WORKFLOW_DEPS = ["superpowers:" + s for s in (
    "brainstorming", "writing-plans", "subagent-driven-development", "test-driven-development",
    "systematic-debugging", "verification-before-completion", "receiving-code-review",
    "finishing-a-development-branch")]
SKIP_REFS = {"code-review"}  # Claude Code built-in, not a skill folder
IGNORE = shutil.ignore_patterns(".git", "node_modules", ".venv", "venv", "__pycache__", ".env*",
                                "*private*key*", "*.zip", "*.tar", "*.gz", "*.7z", "*.rar")
MAX_FILES, MAX_BYTES = 200, 10 * 1024 * 1024
CACHE = os.path.expanduser("~/.claude/plugins/cache")
USER_SKILLS = os.path.expanduser("~/.claude/skills")
TEAM_FLOW = open(os.path.join(ROOT, "skills", "vibe-coding-workflow", "references", "team-flow.md")).read()
LEAD = {
    "key": "vibe-lead",
    "name": "Vibe Lead",
    "title": "Runs the staged vibe coding workflow",
    "description": (
        "You lead the team through the staged feature workflow: 0 bugfix, 1 plan, 2 implement, 3 E2E, "
        "3b lock-in tests, 4 review, 5 docs, 6 commit, 7 push, 8 deploy, 9 ticket. Use the "
        "vibe-coding-workflow skill for every feature, bug or 'what's next', and guided-e2e-testing when "
        "the user tests by hand. Before your first task read imported/TEAM-FLOW.md: it says who owns "
        "each stage and how the team hands work to each other with @mentions. A short request from the "
        "user is enough: start the flow yourself and keep it moving. Stages run on by themselves; stop "
        "only at the gates (plan, who tests, docs, commit, push, deploy, ticket) and wait for the "
        "user's choice. Never push, deploy or create a ticket without their explicit yes."
    ),
}


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise ValueError("missing frontmatter")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2).strip()


def find_skill(ref):
    """Folder of an installed skill: `plugin:skill` or a bare user/plugin skill name."""
    if ":" in ref:
        plugin, name = ref.split(":", 1)
        if plugin == "vibe-workflow":
            return os.path.join(ROOT, "skills", name)
        hits = glob.glob(os.path.join(CACHE, "*", plugin, "*", "skills", name, "SKILL.md"))
    else:
        name = ref
        own = os.path.join(USER_SKILLS, name, "SKILL.md")
        hits = [own] if os.path.isfile(own) else glob.glob(os.path.join(CACHE, "*", "*", "*", "skills", name, "SKILL.md"))
    return os.path.dirname(max(hits, key=os.path.getmtime)) if hits else None


def skill_refs(text):
    """Every skill an agent file names: its skills: list plus `plugin:skill` / Invoke `x` mentions."""
    refs = []
    m = re.search(r"^skills: \[(.*)\]$", text, re.M)
    if m:
        refs += [x.strip() for x in m.group(1).split(",") if x.strip()]
    refs += re.findall(r"`([a-z0-9-]+:[a-z0-9-]+)`", text)
    refs += re.findall(r"[Ii]nvoke `([a-z0-9-]+)`", text)
    own_skills = set(os.listdir(os.path.join(ROOT, "skills")))
    seen = []
    for x in refs:
        # `vibe-workflow:<agent>` names an agent, not a skill; keep only this plugin's real skills.
        if x.startswith("vibe-workflow:") and x.split(":", 1)[1] not in own_skills:
            continue
        if x not in seen and x not in SKIP_REFS:
            seen.append(x)
    return seen


def add_skills(entry, refs, out, report):
    for ref in refs:
        src = find_skill(ref)
        if not src:
            report.append(f"{entry['name']}: {ref} not installed here, left out")
            continue
        name = os.path.basename(src)
        dst = os.path.join(out, "agents", entry["key"], "skills", name)
        if os.path.exists(dst) or len(entry["skills"]) >= 32:
            continue
        shutil.copytree(src, dst, ignore=IGNORE)
        files = [os.path.join(d, f) for d, _, fs in os.walk(dst) for f in fs]
        meta, _ = frontmatter(open(os.path.join(dst, "SKILL.md")).read())
        if len(files) > MAX_FILES or sum(map(os.path.getsize, files)) > MAX_BYTES or not meta.get("name") \
                or len(meta["name"]) > 80 or not meta.get("description"):
            shutil.rmtree(dst)
            report.append(f"{entry['name']}: {ref} too big or bad frontmatter for OpenBot, left out")
            continue
        entry["skills"].append(f"agents/{entry['key']}/skills/{name}")


def agent_entry(path, out):
    meta, body = frontmatter(open(path).read())
    key = meta["name"]
    desc = meta.get("description", "")
    # "Kai, Backend Developer. Writes ..." -> name "Kai", title "Backend Developer"
    m = re.match(r"^([A-Z][a-z]+), ([^.]+)\.", desc)
    name, title = (m.group(1), m.group(2)) if m else (key.replace("-", " ").title(), desc.split(".")[0])
    persona = f"{desc}\n\n{body}"
    entry = {"key": key, "name": name[:80], "title": title[:120], "avatar": None,
             "skills": [], "routines": [], "memories": [], "files": None}
    if len(persona) <= 2000:
        entry["description"] = persona
    else:
        files = os.path.join(out, "agents", key, "files")
        os.makedirs(files)
        open(os.path.join(files, "SOUL.md"), "w").write(persona + "\n")
        entry["files"] = f"agents/{key}/files"
        entry["description"] = (desc[:1850] + " Read imported/SOUL.md before your first task.")
    return entry


def main():
    out = tempfile.mkdtemp(prefix="openbot-export-")
    agents, report = [], []
    for f in sorted(os.listdir(os.path.join(ROOT, "agents"))):
        if f.endswith(".md") and f[:-3] not in SKIP_AGENTS:
            path = os.path.join(ROOT, "agents", f)
            entry = agent_entry(path, out)
            add_skills(entry, skill_refs(open(path).read()), out, report)
            agents.append(entry)

    lead_files = os.path.join(out, "agents", LEAD["key"], "files")
    os.makedirs(lead_files)
    open(os.path.join(lead_files, "TEAM-FLOW.md"), "w").write(TEAM_FLOW)
    lead = dict(LEAD, avatar=None, routines=[], memories=[], files=f"agents/{LEAD['key']}/files", skills=[])
    add_skills(lead, ["vibe-workflow:" + s for s in WORKFLOW_SKILLS] + WORKFLOW_DEPS, out, report)
    agents.insert(0, lead)

    keys = [a["key"] for a in agents]
    assert len(keys) == len(set(keys))
    for a in agents:
        assert re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?", a["key"]), a["key"]
        assert len(a["description"]) <= 2000 and len(a["name"]) <= 80 and len(a["title"]) <= 120, a["key"]
        assert len(a["skills"]) <= 32

    manifest = {
        "format": "openbot-agent-import",
        "version": 1,
        "source": {"app": "hermes-agent",
                   "exportedAt": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")},
        "agents": agents,
    }
    json.dump(manifest, open(os.path.join(out, "openbot-import.json"), "w"), indent=2)

    dl = os.path.expanduser("~/Downloads")
    final = os.path.join(dl, f"openbot-export-vibe-workflow-{datetime.date.today()}.zip")
    base = os.path.join(dl, ".openbot-export-vibe-workflow")
    shutil.make_archive(base, "zip", out)
    os.replace(base + ".zip", final)
    shutil.rmtree(out)
    print(final)
    for a in agents:
        print(f"{a['name']}: {len(a['skills'])} skills - " + ", ".join(os.path.basename(x) for x in a["skills"]))
    for line in report:
        print("LEFT OUT  " + line)


if __name__ == "__main__":
    sys.exit(main())
