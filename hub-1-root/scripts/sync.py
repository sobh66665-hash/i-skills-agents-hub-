#!/usr/bin/env python3
"""Keep skills consistent.

1. Inject the block between COMMON-RULES markers (policies/COMMON-RULES.md)
   into every skills/*/SKILL.md.
2. Mirror skills/ into .claude/skills/ and .agents/skills/.

Usage:
    python scripts/sync.py          # apply
    python scripts/sync.py --check  # exit 1 if anything is out of sync (for CI)
"""
import filecmp, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
MIRRORS = [os.path.join(ROOT, ".claude", "skills"), os.path.join(ROOT, ".agents", "skills")]
START, END = "<!-- COMMON-RULES:START -->", "<!-- COMMON-RULES:END -->"
pat = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)


def common_block():
    t = open(os.path.join(ROOT, "policies", "COMMON-RULES.md"), encoding="utf-8").read()
    m = pat.search(t)
    if not m:
        sys.exit("COMMON-RULES markers not found in policies/COMMON-RULES.md")
    return m.group(0)


def desired_skill_text(path, block):
    t = open(path, encoding="utf-8").read()
    if not pat.search(t):
        sys.exit(f"{path}: missing COMMON-RULES markers")
    return pat.sub(lambda _m: block, t)


def trees_equal(a, b):
    if not os.path.isdir(b):
        return False
    cmp = filecmp.dircmp(a, b)
    if cmp.left_only or cmp.right_only or cmp.diff_files or cmp.funny_files:
        return False
    return all(trees_equal(os.path.join(a, d), os.path.join(b, d)) for d in cmp.common_dirs)


def main():
    check = "--check" in sys.argv
    block = common_block()
    problems = []
    for name in sorted(os.listdir(SKILLS)):
        p = os.path.join(SKILLS, name, "SKILL.md")
        if not os.path.isfile(p):
            continue
        want = desired_skill_text(p, block)
        have = open(p, encoding="utf-8").read()
        if want != have:
            if check:
                problems.append(f"common rules out of date: skills/{name}/SKILL.md")
            else:
                open(p, "w", encoding="utf-8").write(want)
                print(f"updated common rules: skills/{name}/SKILL.md")
    for m in MIRRORS:
        if trees_equal(SKILLS, m):
            continue
        rel = os.path.relpath(m, ROOT)
        if check:
            problems.append(f"mirror out of sync: {rel}")
        else:
            shutil.rmtree(m, ignore_errors=True)
            shutil.copytree(SKILLS, m)
            print(f"mirrored skills/ -> {rel}")
    if check:
        if problems:
            print("\n".join(problems)); print("Run: python scripts/sync.py"); sys.exit(1)
        print("OK: skills are in sync")


if __name__ == "__main__":
    main()
