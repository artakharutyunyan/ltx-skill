---
updated: 2026-08-14
verified: 2026-08-14
---

# Model / Surface Matrix

**Everything in this file is source-dated. Re-verify before relying on it
for anything billed or capability-gated — these facts change between
releases and this file will drift out of date.** Sources are linked at the
bottom.

## This package targets both 2.3 and 2.5

This package covers **both** checkpoint generations in the LTX-2 family
rather than pinning to one. Skills and scripts take a version parameter
(`2.3` or `2.5`); default to asking rather than silently picking one when
the user hasn't said and the choice materially affects cost, resolution,
or feature availability.

As of 2026-08-14:

- **`ltx-2-5-*`** is the newer line, released 2026-08-11 (three days
  before this file's verification date — treat everything about it as
  freshly launched and more likely to shift). Adds native multishot
  scenes, auto-duration (predicts clip length instead of a fixed frame
  count), and native 4K HDR output. Component-based open weights (separate
  transformer/encoder/VAE files) rather than single-file checkpoints.
- **`ltx-2-3-*`** (`ltx-2-3-fast`, `ltx-2-3-pro`) is the prior generation —
  **still live and separately priced** on the hosted API, not deprecated.
  Single-file checkpoints, and more mature third-party ComfyUI tooling
  (community FP8/MXFP8 quantizations) at time of writing.
- The older bare `ltx-2` tier (`ltx-2-fast`, `ltx-2-pro`, pre-2.3) is
  deprecated and scheduled for removal **2026-08-15**. Never route new
  work here.

### When to prefer which

| Situation | Prefer |
|---|---|
| Multishot scene in one generation, avoid hand-planning a sequence | 2.5 |
| Local GPU, want the widest choice of community quantizations today | 2.3 |
| Smallest/fastest checkpoint on limited VRAM | 2.3 distilled-FP8 (broadest third-party quant coverage at time of writing) |
| Want auto-duration instead of specifying frame count | 2.5 |
| No strong reason either way | Ask the user rather than picking silently; state whichever default you use out loud |

## Model facts (open weights)

Common to both lines unless noted:

- 22B-parameter DiT-based audio-video foundation model.
- Checkpoint variants: **dev**, **distilled**, **fast**, **pro**.
- Distilled variants support as few as 8 denoising steps at CFG=1.
- Inputs: text, image, video, audio (and depth, via IC-LoRA control).
- Open-weight releases (per public reporting) claim up to **4K
  resolution, 50 fps** — a headline capability claim, not a confirmed
  floor for every tier/surface combination. Verify per-surface limits
  below before assuming a specific request will succeed.
- **2.5-specific:** native multishot scenes (multiple shots in one
  generation call), auto-duration (model predicts clip length instead of
  a fixed frame count you specify), native 4K HDR output.
- **2.3-specific:** fixed frame-count specification (no auto-duration);
  single-file checkpoints simplify local setup relative to 2.5's
  component-based weights.

## Hosted API — pricing (as of 2026-08-14, from docs.ltx.io/pricing)

| Mode | Model | Price | Resolution |
|---|---|---|---|
| T2V / I2V | `ltx-2-3-fast` | $0.03–$0.24 / sec | 720p–4K (price scales with resolution) |
| T2V / I2V | `ltx-2-3-pro` | $0.04–$0.32 / sec | 720p–4K |
| T2V / I2V | `ltx-2-5-fast` | $0.09–$0.30 / sec | 720p–4K |
| T2V / I2V | `ltx-2-5-pro` | $0.12–$0.17 / sec | 720p–1080p |
| Audio-to-video | `ltx-2-3-pro` | $0.10 / sec | 1080p only |
| Audio-to-video | `ltx-2-5-fast` | $0.13 / sec | 1080p only |
| Audio-to-video | `ltx-2-5-pro` | $0.17 / sec | 1080p only |
| Video edit / extend | `ltx-2-3-pro` | $0.10 / sec | 1080p |
| HDR upscale | `ltx-2-3-pro` | $0.20–$0.80 / sec | tiered by input resolution |
| Reframe | `ltx-2-3-pro` | $0.10–$0.20 / sec | tiered by output resolution |

`ltx-2-5-pro` is priced only up to 1080p in this snapshot despite the
line's 4K capability claim — 4K may be `fast`-tier-only, gated, or simply
not yet priced at fetch time. Confirm before assuming a 4K `pro` request
is available.

Billing is per **output** duration for creation endpoints; HDR
upscale/reframe bill per **input** duration. Prepaid credits are held
against the maximum possible duration of the request — for 2.5's
auto-duration mode, that means the hold is sized to the *maximum* the
model could choose, not a duration you specified, until the job resolves.

Notable gap as of this writing: **audio-to-video, extend, and reframe are
not listed for `ltx-2-3-fast`** — those modes appear `pro`-only on the 2.3
line. Confirm current availability in the live docs before routing a
request to `fast` for one of these modes.

## Hosted API — endpoints

- `v1/text-to-video` (sync), `v2/text-to-video` (async)
- `v1/image-to-video` (sync), `v2/image-to-video` (async)
- Retake, extend, and reframe are separate operations layered on an
  existing generation, not new T2V/I2V calls — see
  [`skills/ltx-api/SKILL.md`](../skills/ltx-api/SKILL.md).

## Local / open-weight checkpoints

See [`local-hardware-profiles.md`](local-hardware-profiles.md) for the
full VRAM/quantization table for both lines. Headline points:

- FP8 checkpoints (both lines) require RTX 40-series or newer (Ada
  Lovelace+); RTX 30-series cannot run standard FP8 (an MXFP8 workaround
  exists for some 2.3 checkpoints; 2.5 community quantizations are newer
  and less consistently available at time of writing).
- BF16 (full-precision) checkpoints need 32GB+ VRAM or sequential
  offloading, on either line.
- 2.3 requires a dedicated VAE (`taeltx2_3.safetensors`) alongside the
  checkpoint. 2.5 ships **dual VAE decoders** (diffusion and
  convolutional variants) as separate component files — not a drop-in
  replacement for the 2.3 VAE.
- Text encoding: **Gemma 3 (12B)** for 2.3, **Gemma 4 (12B, with
  projection)** for 2.5 — the two are not interchangeable; using the wrong
  encoder with a checkpoint is a `skills/ltx-troubleshoot/SKILL.md` case,
  not a compatible fallback.

## ComfyUI

See [`comfyui-workflows.md`](comfyui-workflows.md) for node names, folder
layout, and supported workflow types on both lines. 2.5 shipped official
first-party ComfyUI workflow templates on release day
(2026-08-11); 2.3's ComfyUI ecosystem is older and has broader
community-contributed workflow/quantization coverage.

## Sources (fetched 2026-08-14)

- https://github.com/Lightricks/LTX-2
- https://github.com/Lightricks/ComfyUI-LTXVideo
- https://docs.ltx.io/pricing
- https://help.ltx.io/hc/en-us/articles/32478713737618-Understanding-LTX-2-API-Pricing
- https://huggingface.co/Lightricks/LTX-2.3-fp8
- https://huggingface.co/Lightricks/LTX-2.5
- https://ltxworkflow.com/models
- https://comfyui-wiki.com/en/news/2026-08-11-ltx-2-5-open-weights-release

None of these were fetched via an authenticated session — treat pricing
and availability facts as "as publicly documented on this date," not as
contractually guaranteed. The 2.5 entries here are especially fresh
(released three days before this file's verification date) — re-verify
before relying on them more than you would the 2.3 entries.
