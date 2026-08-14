from pathlib import Path

from validate_repo import (
    Report,
    check_evals,
    check_freshness,
    check_links,
    check_prompt_lint_selftest,
    check_routing_table_targets,
    check_schemas,
    check_skill_frontmatter,
    parse_frontmatter,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_parse_frontmatter_basic():
    text = "---\nname: foo\nupdated: 2026-08-14\n---\n\nBody text\n"
    fm = parse_frontmatter(text)
    assert fm == {"name": "foo", "updated": "2026-08-14"}


def test_parse_frontmatter_missing_returns_none():
    assert parse_frontmatter("no frontmatter here") is None


def test_repo_skill_frontmatter_is_valid():
    report = Report()
    found = check_skill_frontmatter(report)
    assert report.errors == []
    assert len(found) == 15


def test_repo_routing_targets_resolve():
    report = Report()
    found = check_skill_frontmatter(Report())
    found = check_skill_frontmatter(report)
    check_routing_table_targets(report, found)
    assert report.errors == []


def test_repo_schemas_are_valid():
    report = Report()
    check_schemas(report)
    assert report.errors == []


def test_repo_links_resolve():
    report = Report()
    check_links(report)
    assert report.errors == []


def test_repo_freshness_warns_not_errors_by_default():
    report = Report()
    check_freshness(report, release=False)
    assert report.errors == []


def test_prompt_lint_selftest_passes():
    report = Report()
    check_prompt_lint_selftest(report)
    assert report.errors == []


def test_eval_cases_shape_if_present():
    report = Report()
    check_evals(report)
    assert report.errors == []
