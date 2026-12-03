#!/usr/bin/env python3
"""Validate skill files and eval cases. Exit 1 on any problem."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
REQUIRED_HEADINGS = ["## Identity and source boundary", "## Mission", "## When to use", "## Output format", "## Common rules", "## Escalation"]
PERSON_NAMES = ["buffett", "bezos", "kaplan", "downe", "chambers"]
errors = []


def err(msg):
    errors.append(msg)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    d = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            d[k.strip()] = v.strip()
    return d


names = []
for name in sorted(os.listdir(SKILLS)):
    d = os.path.join(SKILLS, name)
    if not os.path.isdir(d):
        continue
    names.append(name)
    p = os.path.join(d, "SKILL.md")
    if not os.path.isfile(p):
        err(f"{name}: SKILL.md missing"); continue
    text = open(p, encoding="utf-8").read()
    fm = frontmatter(text)
    if fm is None:
        err(f"{name}: frontmatter missing"); continue
    if fm.get("name") != name:
        err(f"{name}: frontmatter name '{fm.get('name')}' != folder name")
    desc = fm.get("description", "")
    if not desc.startswith("Use when"):
        err(f"{name}: description must start with 'Use when'")
    if len(desc) > 1024:
        err(f"{name}: description longer than 1024 chars")
    if "allowed-tools" not in fm:
        err(f"{name}: allowed-tools missing (read-only must be enforced by tools)")
    elif re.search(r"\b(Write|Edit|Bash|WebFetch|NotebookEdit)\b", fm["allowed-tools"]):
        err(f"{name}: allowed-tools contains a write/execute tool: {fm['allowed-tools']}")
    low = (name + " " + desc).lower()
    for pn in PERSON_NAMES:
        if pn in low:
            err(f"{name}: named person '{pn}' in name/description")
    for h in REQUIRED_HEADINGS:
        if h not in text:
            err(f"{name}: missing heading '{h}'")
    if "<!-- COMMON-RULES:START -->" not in text:
        err(f"{name}: common rules markers missing")
    if len(text.encode()) > 8000:
        err(f"{name}: SKILL.md larger than 8 KB; move detail to references/")
    if not os.path.isfile(os.path.join(d, "references", "output-template.md")):
        err(f"{name}: references/output-template.md missing")

cases_path = os.path.join(ROOT, "evals", "cases.json")
if os.path.isfile(cases_path):
    cases = json.load(open(cases_path, encoding="utf-8"))
    ids = set()
    for c in cases["cases"]:
        if c["id"] in ids:
            err(f"eval {c['id']}: duplicate id")
        ids.add(c["id"])
        if c["skill"] not in names:
            err(f"eval {c['id']}: unknown skill {c['skill']}")
        for f in c.get("inputs", []):
            if not os.path.isfile(os.path.join(ROOT, "evals", f)):
                err(f"eval {c['id']}: input file missing {f}")
        if not c.get("must_include") or not c.get("must_not"):
            err(f"eval {c['id']}: needs must_include and must_not")

if errors:
    print("VALIDATION FAILED"); print("\n".join(" - " + e for e in errors)); sys.exit(1)
print(f"OK: {len(names)} skills validated" + (", eval cases validated" if os.path.isfile(cases_path) else ""))
