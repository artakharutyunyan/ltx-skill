---
updated: 2026-08-14
verified: 2026-08-14
---

# API Status

Operational detail layer on top of
[`model-surface-matrix.md`](model-surface-matrix.md)'s pricing table —
read that file first for the numbers; this file covers request shape and
lifecycle.

## Base facts (as of 2026-08-14)

- Base docs: https://docs.ltx.io
- Auth: bearer API key (`LTX_API_KEY` in this package's scripts —
  see [`skills/ltx-api/SKILL.md`](../skills/ltx-api/SKILL.md)).
- Sync endpoints (`v1/*`) return the result directly; async endpoints
  (`v2/*`) return a job handle to poll.
- Deprecation: the bare `ltx-2` tier (`ltx-2-fast`/`ltx-2-pro`, i.e.
  pre-2.3) is billed at legacy rates until removal on **2026-08-15**. Do
  not build new integrations against it — use `ltx-2-3-*` or `ltx-2-5-*`.

## Request lifecycle (async / v2)

1. Submit request → receive job ID.
2. Poll job status.
3. On completion, retrieve output URL(s).
4. For retake/extend/reframe/HDR-upscale, submit a follow-up request
   referencing the original job/output, not a fresh T2V/I2V call.

`scripts/compile_api_request.py` builds the payload for step 1 and
validates it against
[`../schemas/generation-request.schema.json`](../schemas/generation-request.schema.json),
but does not perform steps 2–4 unless invoked with `--live` — see
[SECURITY.md](../SECURITY.md).

## Cost control

- Prepaid credits are held against the **maximum possible** duration of a
  request at submission time, not the actual output duration — a request
  that could produce up to 20s holds credit for 20s even if the model
  settles on something shorter. Budget accordingly for iteration loops.
- HDR-upscale and reframe bill per **input** duration, not output — a
  4K HDR pass on a 10s clip is priced off the 10s input regardless of
  output resolution.
- Prefer `fast`/`distilled` tiers for iteration and reserve `pro` calls
  (and definitely audio-to-video/extend/reframe, which are `pro`-only on
  the 2.3 line per current docs) for near-final takes.
- On 2.5, auto-duration means you don't set an exact frame count — but the
  credit hold is still sized to the request's maximum possible duration,
  so a loosely-scoped prompt that could plausibly run long holds more
  credit than a tightly-scoped one, even before generation starts.

## Before anything billed

Re-fetch `docs.ltx.io/pricing` and confirm the model ID, resolution tier,
and per-second rate you're about to use still match what's in
`model-surface-matrix.md`. This file and that one are both snapshots
dated 2026-08-14 — treat any gap between "what this file says" and "what
the live docs say" as the live docs winning, and flag the drift so this
file can be updated (`scripts/validate_repo.py --check-freshness` warns
when `verified:` dates exceed 30 days old).
