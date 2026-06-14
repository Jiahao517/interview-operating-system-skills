#!/usr/bin/env python3
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = [
    "opportunity-card-generator",
    "jd-risk-analyzer",
    "interview-battle-card",
    "post-interview-review",
    "probability-action-engine",
    "offer-decision-planner",
    "script-library-adapter",
]
FORBIDDEN = [
    "TODO",
    "iCloud~md~obsidian",
    "知识库/面试/推进",
    "真实",
    "zhongjiahao/Library/Mobile Documents",
]


def fail(message):
    print(f"[FAIL] {message}")
    return 1


def read(path):
    return path.read_text(encoding="utf-8")


def validate_skill(skill):
    base = ROOT / "skills" / skill
    required = [
        base / "SKILL.md",
        base / "agents" / "openai.yaml",
        base / "references" / "schema.md",
        base / "scripts" / "render_markdown.py",
        base / "examples" / "input.json",
        base / "examples" / "expected.md",
    ]
    for path in required:
        if not path.exists():
            return fail(f"{skill}: missing {path.relative_to(ROOT)}")

    combined = "\n".join(read(path) for path in required if path.suffix in {".md", ".yaml", ".py", ".json"})
    for forbidden in FORBIDDEN:
        if forbidden in combined:
            return fail(f"{skill}: contains forbidden marker {forbidden!r}")

    skill_md = read(base / "SKILL.md")
    if not re.match(r"^---\nname: " + re.escape(skill) + r"\ndescription: .+\n---", skill_md, re.S):
        return fail(f"{skill}: invalid SKILL.md frontmatter")
    if "用户输入必须先脱敏" not in skill_md:
        return fail(f"{skill}: missing privacy boundary")

    with (base / "examples" / "input.json").open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or not data:
        return fail(f"{skill}: example input is not a non-empty object")

    output = subprocess.run(
        [sys.executable, str(base / "scripts" / "render_markdown.py"), str(base / "examples" / "input.json")],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if output.returncode != 0:
        print(output.stdout)
        print(output.stderr)
        return fail(f"{skill}: render_markdown.py failed")

    out_path = base / "examples" / "input.md"
    if not out_path.exists():
        return fail(f"{skill}: renderer did not create examples/input.md")
    rendered = read(out_path)
    if not rendered.startswith("# "):
        return fail(f"{skill}: rendered markdown missing title")
    if "##" not in rendered:
        return fail(f"{skill}: rendered markdown missing sections")

    expected = read(base / "examples" / "expected.md")
    if rendered.strip() != expected.strip():
        return fail(f"{skill}: rendered markdown differs from expected.md")

    if skill == "probability-action-engine":
        offer = data["probabilities"]["offer_probability"]
        accept = data["probabilities"]["self_accept_probability"]
        final_probability = data["probabilities"]["final_decision_probability"]
        if round(offer * accept, 4) != round(final_probability, 4):
            return fail("probability-action-engine: final probability is not offer * self_accept")

    print(f"[OK] {skill}")
    return 0


def main():
    failures = 0
    for skill in SKILLS:
        failures += validate_skill(skill)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
