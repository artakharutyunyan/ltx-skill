# Changelog

All notable changes to this project are documented here.

## [0.1.0] — 2026-08-14

Initial release.

- Root router (`SKILL.md`) with fast-lane and gated-workflow routing.
- 15 skill modules covering interview, prompt writing, sequencing,
  continuation, audio-video sync, camera, motion, characters, reference
  workflow, retake, and the three execution surfaces (API, ComfyUI, local).
- 10 reference documents, including a source-dated model/API surface matrix
  and a local hardware profile table.
- 5 JSON Schemas for project state, shot contracts, prompt specs,
  generation requests, and take reviews.
- Validation pipeline: repo validator, prompt linter, ComfyUI workflow
  validator, and an offline API request compiler/dry-run tool.
- Test suite (pytest) and a small eval fixture set.
- CI workflow running the offline validation suite on every push.

Scope note: this is a leaner v1 than comparable skill packages in this
space — runtime skill content is kept separate from maintainer tooling, and
the skill count is intentionally capped rather than grown indefinitely. See
`references/model-surface-matrix.md` for what is and isn't covered yet.
