---
updated: 2026-08-14
verified: 2026-08-14
---

# Local Hardware Profiles

Checkpoint choice for local/self-hosted LTX inference is a VRAM decision
first. Covers both the 2.3 and 2.5 lines — they use **different file
layouts** (2.3: single-file checkpoints; 2.5: component-based weights),
so don't mix files across lines.

Sources: ltxworkflow.com/models, huggingface.co/Lightricks/LTX-2.3-fp8,
huggingface.co/Lightricks/LTX-2.5, comfyui-wiki.com's 2026-08-11 LTX-2.5
release note — all fetched 2026-08-14. Checkpoint filenames and sizes are
exactly the kind of fact that changes with new uploads, and the 2.5 entries
are three days old at time of writing; treat this table as a starting
point, not ground truth, and confirm the file actually present at the
source before downloading.

## LTX-2.3 checkpoint table (single-file)

| Checkpoint | VRAM | Quantization | Size | GPU requirement |
|---|---|---|---|---|
| `ltx-2.3-22b-dev-fp8.safetensors` | 16GB+ | FP8 (official) | ~29.1 GB | RTX 40-series+ |
| `ltx-2.3-22b-distilled-fp8.safetensors` | 16GB+ | FP8 (official) | ~29.5 GB | RTX 40-series+ |
| `ltx-2.3-22b-distilled-1.1_transformer_only_fp8_scaled.safetensors` | 16GB+ | FP8 (community, Kijai v1.1) | ~25.2 GB | RTX 40-series+ |
| `ltx-2.3-22b-distilled-1.1_transformer_only_mxfp8_block32.safetensors` | 16GB+ | MXFP8 (community) | ~25 GB | RTX 30-series workaround |
| `ltx-2.3-22b-dev_transformer_only_fp8_input_scaled.safetensors` | 16GB+ | FP8 (community) | ~25 GB | RTX 40-series+ |
| `ltx-2.3-22b-dev_transformer_only_mxfp8_block32.safetensors` | 16GB+ | MXFP8 (community) | ~25 GB | RTX 30-series workaround |
| `ltx-2.3-22b-dev-nvfp4.safetensors` | 16GB+ | NVFP4 | ~21.7 GB | RTX 50-series (native) |
| `ltx-2.3-22b-distilled-1.1.safetensors` | 24GB+ | BF16 (official v1.1) | ~46.1 GB | sequential offload recommended |
| `ltx-2.3-22b-distilled-1.1_transformer_only_bf16.safetensors` | 32GB+ | BF16 (community) | ~44 GB | 48GB, or sequential offload |
| `ltx-2.3-22b-dev.safetensors` | 32GB+ | BF16 (official) | ~42 GB | sequential offload on 32GB |
| `ltx-2.3-22b-dev_transformer_only_bf16.safetensors` | 32GB+ | BF16 (community) | ~44 GB | sequential offload on 32GB |

A dedicated VAE, `taeltx2_3.safetensors`, is required alongside any of the
above — it is not bundled into the checkpoint files.

## LTX-2.5 checkpoint table (component-based)

| Component | Quantization | Notes |
|---|---|---|
| `ltx-2.5-22b-dev-transformer-bf16.safetensors` | BF16 (official) | Full model, used by guided two-stage pipelines |
| `ltx-2.5-22b-distilled-transformer-bf16.safetensors` | BF16 (official) | Far fewer steps than `dev` |
| Community FP8 (e.g. `guillaume127/LTX-2.5-FP8`) | FP8 | ~21.5 GB, down from ~42 GB BF16 — third-party, not an official Lightricks upload |
| `gemma4-12b-with-proj-ltx-2.5-bf16.safetensors` | BF16 | Text encoder (Gemma 4 + projection) — required, separate download |
| Dual VAE decoders (diffusion + convolutional) | — | Component files, not a single VAE like 2.3's `taeltx2_3.safetensors` |
| Spatial / temporal upscalers | — | Separate component files for the 4K HDR path |

Official quantization control is via `--quantization fp8-cast` (CLI) or
`QuantizationPolicy.fp8_cast()` (Python) applied to the BF16 checkpoint at
load time, rather than a separate official FP8 file per checkpoint — the
official 2.3 workflow instead ships pre-quantized FP8 files directly. This
is a real workflow difference between the two lines, not just a naming
one: confirm which pattern the tooling you're using expects before
assuming a pre-quantized file exists.

FP8 (either line) requires RTX 40-series or newer. 2.5's community
quantization ecosystem is three days old at time of writing and should be
expected to be less complete/stable than 2.3's.

## Choosing a profile

| You have | 2.3 | 2.5 |
|---|---|---|
| RTX 40/50-series, 16GB VRAM | Official FP8 (or NVFP4 on 50-series) distilled/dev | `--quantization fp8-cast` over the BF16 distilled transformer |
| RTX 30-series, 16GB VRAM | MXFP8 community build, or move to the hosted API | Move to the hosted API — no confirmed 30-series path yet |
| 24–32GB VRAM | BF16 distilled with sequential offload, or FP8 for headroom | BF16 distilled transformer with sequential offload |
| 48GB+ VRAM | BF16 dev, no offload needed | BF16 dev transformer, no offload needed |
| No local GPU, or below the VRAM floor for your line | Use `skills/ltx-api/SKILL.md` instead | Use `skills/ltx-api/SKILL.md` instead |

## Disk and text encoder

- Budget **100GB+ free disk** for models + cache, on either line (per
  Lightricks' ComfyUI-LTXVideo setup notes).
- Text encoding requires **Gemma 3 (12B)** for 2.3 —
  `models/text_encoders/gemma-3-12b-it-qat-q4_0-unquantized/` — or
  **Gemma 4 (12B, with projection)** for 2.5 — the encoders are not
  interchangeable between lines.

## Sampling notes

- Distilled checkpoints (either line): as few as 8 steps at CFG=1 — do not
  apply a standard 20–30 step / CFG 7 workflow meant for `dev` to a
  distilled checkpoint; it will not produce a proportionally better result
  and wastes the checkpoint's speed advantage.
- `dev` checkpoints (either line) behave like a standard diffusion model —
  normal step-count/CFG tradeoffs apply.
- 2.5's auto-duration mode predicts clip length before diffusion begins —
  local workflows that expect a fixed frame count (most 2.3 workflows,
  and any 2.5 workflow ported from a 2.3 template) need an explicit
  duration override; don't assume auto-duration is active by default in a
  ported workflow.

If a specific hardware combination isn't covered here, that's a
[`skills/ltx-troubleshoot/SKILL.md`](../skills/ltx-troubleshoot/SKILL.md)
or `skills/ltx-local/SKILL.md` case — don't guess a VRAM budget.
