#!/usr/bin/env python3
"""Offline structural validator for this repository. No network calls.

Checks:
  1. Root SKILL.md and every skills/*/SKILL.md have valid frontmatter.
  2. Every skill directory referenced in root SKILL.md's routing tables
     actually exists.
  3. Every schemas/*.json file is valid JSON and compiles as a JSON Schema
     (if jsonschema is installed).
  4. Every references/*.md and skills/*/SKILL.md relative markdown link
     resolves to a real file.
  5. Reference doc freshness: warns (or, with --release, fails) when a
     `verified:` date is more than 30 days before today.
  6. prompt_lint self-test: known-good/known-bad prompts get the expected
     verdict.
  7. evals/eval-cases.json (if present) is valid JSON matching its own
     minimal shape.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    @property
    def ok(self) -> bool:
        return not self.errors


def parse_frontmatter(text: str) -> dict | None:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return None
    fields: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def check_skill_frontmatter(report: Report) -> set[str]:
    found_skills: set[str] = set()

    root_skill = REPO_ROOT / "SKILL.md"
    if not root_skill.exists():
        report.error("missing root SKILL.md")
    else:
        fm = parse_frontmatter(root_skill.read_text())
        if fm is None:
            report.error("SKILL.md: missing YAML frontmatter")
        else:
            for required in ("name", "version", "description", "updated"):
                if required not in fm:
                    report.error(f"SKILL.md: frontmatter missing '{required}'")

    skills_dir = REPO_ROOT / "skills"
    if not skills_dir.is_dir():
        report.error("missing skills/ directory")
        return found_skills

    for skill_dir in sorted(skills_dir.iterdir()):
        if not skill_dir.is_dir():
            continue
        skill_md = skill_dir / "SKILL.md"
        found_skills.add(skill_dir.name)
        if not skill_md.exists():
            report.error(f"{skill_dir.name}: missing SKILL.md")
            continue
        fm = parse_frontmatter(skill_md.read_text())
        if fm is None:
            report.error(f"{skill_dir.name}/SKILL.md: missing YAML frontmatter")
            continue
        for required in ("name", "description", "updated"):
            if required not in fm:
                report.error(f"{skill_dir.name}/SKILL.md: frontmatter missing '{required}'")
        if fm.get("name") != skill_dir.name:
            report.error(
                f"{skill_dir.name}/SKILL.md: frontmatter name '{fm.get('name')}' "
                f"does not match directory name"
            )

    return found_skills


def check_routing_table_targets(report: Report, found_skills: set[str]) -> None:
    root_skill = REPO_ROOT / "SKILL.md"
    if not root_skill.exists():
        return
    text = root_skill.read_text()
    referenced = set(re.findall(r"`ltx-[a-z-]+`", text))
    for ref in referenced:
        name = ref.strip("`")
        if name not in found_skills:
            report.error(f"SKILL.md references unknown skill '{name}' (no skills/{name}/ directory)")


def check_schemas(report: Report) -> None:
    schemas_dir = REPO_ROOT / "schemas"
    if not schemas_dir.is_dir():
        report.error("missing schemas/ directory")
        return

    try:
        import jsonschema
        have_jsonschema = True
    except ImportError:
        have_jsonschema = False
        report.warn("jsonschema not installed — schema files will only be JSON-parsed, not schema-validated")

    for schema_file in sorted(schemas_dir.glob("*.schema.json")):
        try:
            data = json.loads(schema_file.read_text())
        except json.JSONDecodeError as e:
            report.error(f"{schema_file.name}: invalid JSON: {e}")
            continue
        if have_jsonschema:
            try:
                jsonschema.Draft202012Validator.check_schema(data)
            except jsonschema.SchemaError as e:
                report.error(f"{schema_file.name}: invalid JSON Schema: {e.message}")


def check_links(report: Report) -> None:
    md_files = list((REPO_ROOT / "references").glob("*.md")) if (REPO_ROOT / "references").is_dir() else []
    md_files += list((REPO_ROOT / "skills").glob("*/SKILL.md")) if (REPO_ROOT / "skills").is_dir() else []
    if (REPO_ROOT / "SKILL.md").exists():
        md_files.append(REPO_ROOT / "SKILL.md")
    if (REPO_ROOT / "README.md").exists():
        md_files.append(REPO_ROOT / "README.md")

    for md_file in md_files:
        text = md_file.read_text()
        for link in LINK_RE.findall(text):
            if link.startswith(("http://", "https://", "#")):
                continue
            target_path = link.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (md_file.parent / target_path).resolve()
            if not resolved.exists():
                report.error(f"{md_file.relative_to(REPO_ROOT)}: broken relative link '{link}'")


def check_freshness(report: Report, *, release: bool) -> None:
    today = dt.date.today()
    refs_dir = REPO_ROOT / "references"
    if not refs_dir.is_dir():
        return
    for ref_file in sorted(refs_dir.glob("*.md")):
        fm = parse_frontmatter(ref_file.read_text())
        if not fm or "verified" not in fm:
            continue
        try:
            verified = dt.date.fromisoformat(fm["verified"])
        except ValueError:
            report.warn(f"{ref_file.name}: unparseable verified date '{fm['verified']}'")
            continue
        age_days = (today - verified).days
        if age_days > 30:
            msg = f"{ref_file.name}: verified {age_days} days ago (>30) — re-check before relying on it"
            if release:
                report.error(msg)
            else:
                report.warn(msg)


def check_prompt_lint_selftest(report: Report) -> None:
    try:
        from prompt_lint import lint_prompt
    except ImportError as e:
        report.error(f"could not import prompt_lint.py for self-test: {e}")
        return

    good = lint_prompt(
        'A woman lowers her hands and goes still. Medium close-up, slow '
        'push-in that settles. Soft window light from screen-left. '
        'Sound: room tone, near-silence, no score.'
    )
    if not good.ok:
        report.error(f"prompt_lint self-test: expected a clean prompt to pass, got errors: {good.errors}")

    bad = lint_prompt(
        "epic cinematic shot, beautiful stunning breathtaking hyperrealistic 8k masterpiece"
    )
    if bad.ok:
        report.error("prompt_lint self-test: expected adjective-stacked prompt to fail, but it passed")


def check_evals(report: Report) -> None:
    eval_file = REPO_ROOT / "evals" / "eval-cases.json"
    if not eval_file.exists():
        return
    try:
        data = json.loads(eval_file.read_text())
    except json.JSONDecodeError as e:
        report.error(f"evals/eval-cases.json: invalid JSON: {e}")
        return
    if not isinstance(data, list):
        report.error("evals/eval-cases.json: expected a top-level JSON array")
        return
    for i, case in enumerate(data):
        if not isinstance(case, dict) or "id" not in case or "input" not in case:
            report.error(f"evals/eval-cases.json[{i}]: each case needs at least 'id' and 'input'")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true",
                         help="Treat stale (>30 day) verified dates as errors, not warnings.")
    args = parser.parse_args(argv)

    report = Report()
    found_skills = check_skill_frontmatter(report)
    check_routing_table_targets(report, found_skills)
    check_schemas(report)
    check_links(report)
    check_freshness(report, release=args.release)
    check_prompt_lint_selftest(report)
    check_evals(report)

    for w in report.warnings:
        print(f"WARN:  {w}")
    for e in report.errors:
        print(f"ERROR: {e}")

    if report.ok:
        print(f"OK: {len(found_skills)} skills checked, no errors"
              + (f" ({len(report.warnings)} warnings)" if report.warnings else ""))
    else:
        print(f"FAILED: {len(report.errors)} error(s), {len(report.warnings)} warning(s)")

    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
