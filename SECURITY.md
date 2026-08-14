# Security & Trust Boundaries

## What this package is

A set of Markdown skill files, JSON Schemas, and Python validation/utility
scripts. Skill files carry no execution authority of their own — they are
instructions a host agent chooses to read and (hopefully) follow. This
document describes the trust boundaries around the parts that *do* execute
code or touch the network.

## Offline by default

`scripts/validate_repo.py`, `scripts/prompt_lint.py`,
`scripts/validate_comfy_workflow.py`, and `scripts/compile_api_request.py`
perform **no network I/O** in their default invocation. They read local
files, validate structure against `schemas/`, and (for
`compile_api_request.py`) build the JSON payload an API call *would* send,
without sending it.

`compile_api_request.py` requires an explicit `--live` flag plus an
`LTX_API_KEY` environment variable to actually call the Lightricks API.
Without `--live` it only prints the compiled request and exits. This
mirrors a lesson from prior work in this space: a networked tool that can
read API credentials should never be a bare default.

## Installer (`scripts/install_skill.py`)

- Reads only from this repository.
- Writes only under the `--dest` path you pass (defaults to
  `~/.claude/skills/ltx-skill`).
- Stages the copy in a temp directory, then does a single atomic move into
  place. On failure, nothing at the destination is touched.
- Does not invoke `subprocess`, `eval`, or shell out to anything.
- Does not read or transmit any credentials.

## What is *not* enforced

Nothing in this repository can force a host agent to:

- load every reference a skill points to,
- preserve `project-state` continuity correctly between turns,
- apply the safety rewrite path in `skills/ltx-safety/`,
- re-verify a platform fact in `references/model-surface-matrix.md` before
  relying on it for something billed.

These are agent-compliance concerns, not code-enforced ones. Treat this
package as a well-organized instruction set, not a sandboxed runtime.

## Reporting

This is a personal project without a dedicated security contact. Open an
issue on the repository for anything non-sensitive; for anything sensitive,
avoid filing it publicly until you've had a chance to discuss disclosure
timing with the maintainer.
