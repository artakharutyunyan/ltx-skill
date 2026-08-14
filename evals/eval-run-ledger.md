# Eval Run Ledger

Tracks runs of `evals/eval-cases.json` against a live model/agent. This
file is a ledger, not a test suite — `scripts/validate_repo.py` only
checks that `eval-cases.json` itself is well-formed; it does not run
cases against a live model (that would require API credentials and
network access, which the offline validation suite deliberately avoids
— see [SECURITY.md](../SECURITY.md)).

## Format

Each entry: date, git commit, who/what ran it, pass/fail per case,
notes on any check that required human judgment.

## Runs

| Date | Commit | Cases run | Passed | Notes |
|---|---|---|---|---|
| — | — | — | — | No live eval runs recorded yet. See `references/model-surface-matrix.md` — this package was scaffolded 2026-08-14 and has not yet been benchmarked against real LTX generations. |

## How to run one

There is no `scripts/eval_run.py` in this package yet (unlike the
comparable Seedance skill package this was modeled on) — running
`evals/eval-cases.json` against a live model currently means: compile
each case's `input` through the skill routing by hand, generate via
`skills/ltx-api` or `skills/ltx-comfyui`, and manually verify each case's
`checks` against the actual output. Automating this loop (frozen input
digests, blind scoring, no fabricated evidence) is a reasonable next
addition once there's real usage to benchmark against — see the scope
note in `CHANGELOG.md`.
