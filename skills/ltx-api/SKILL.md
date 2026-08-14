---
name: ltx-api
description: Compiles a prompt into a hosted LTX API request (T2V/I2V/A2V/retake/extend/reframe) for either the 2.3 or 2.5 line.
updated: 2026-08-14
---

# ltx-api

## When to use

No local GPU, need endpoints only the hosted API exposes (retake/extend/
reframe/HDR-upscale as separate operations), or async batch generation.

## Steps

1. **Confirm version and tier** against
   [`model-surface-matrix.md`](../../references/model-surface-matrix.md) —
   model ID (`ltx-2-3-fast`, `ltx-2-3-pro`, `ltx-2-5-fast`, `ltx-2-5-pro`),
   resolution ceiling, and whether the requested mode (A2V/extend/reframe)
   is available on the chosen tier. Never use the bare `ltx-2` tier — it's
   deprecated 2026-08-15.
2. **Pick sync vs. async.** `v1/*` returns the result directly; `v2/*`
   returns a job handle to poll. Prefer async for anything non-trivial —
   see [`api-status.md`](../../references/api-status.md).
3. **Compile the request** with `scripts/compile_api_request.py`. It
   builds and validates the JSON payload against
   `schemas/generation-request.schema.json` — dry-run by default, no
   network call.
4. **For retake/extend/reframe/HDR-upscale**, compile a follow-up request
   referencing the original job/output — these are not fresh T2V/I2V
   calls. See [`api-status.md`](../../references/api-status.md) request
   lifecycle.
5. **Check cost implications before going live**: credit hold sizing
   (max possible duration, not actual), and per-input-duration billing
   for HDR-upscale/reframe — see
   [`api-status.md`](../../references/api-status.md) § Cost control.
6. **Go live only with explicit confirmation.**
   `scripts/compile_api_request.py --live` requires `LTX_API_KEY` and an
   explicit `--live` flag — never call it live as a default action; ask
   the user first if this would spend money. See
   [SECURITY.md](../../SECURITY.md).

## Output

A compiled, schema-valid request JSON (dry-run) or the live job
handle/result (only on explicit `--live` confirmation).
