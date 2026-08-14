---
name: ltx-local
description: Picks checkpoint, quantization, and sampler settings for local/self-hosted LTX inference outside ComfyUI.
updated: 2026-08-14
---

# ltx-local

## When to use

Scripted/headless local inference (not ComfyUI) — e.g. driving
`Lightricks/LTX-2`'s Python inference package directly.

## Steps

1. **Confirm version and hardware fit** against
   [`local-hardware-profiles.md`](../../references/local-hardware-profiles.md) —
   VRAM, GPU generation, and which checkpoint/quantization combination
   fits. If nothing fits, route to
   [`skills/ltx-api/SKILL.md`](../ltx-api/SKILL.md) instead of forcing a
   local setup that will fail or thrash.
2. **Pick checkpoint + quantization.** 2.3: choose a single-file
   checkpoint from the table. 2.5: choose the BF16 transformer component
   and, if VRAM-constrained, apply `--quantization fp8-cast` at load time
   (2.5 doesn't ship pre-quantized official files the way 2.3 does — see
   [`local-hardware-profiles.md`](../../references/local-hardware-profiles.md)).
3. **Match the text encoder to the checkpoint line**: Gemma 3 for 2.3,
   Gemma 4 (with projection) for 2.5 — these are not interchangeable;
   using the wrong one is a troubleshooting case, not a compatible
   fallback.
4. **Set sampling by checkpoint type**: distilled → as few as 8 steps,
   CFG=1; dev → standard step-count/CFG tradeoffs apply. Don't apply a
   `dev`-tuned sampler config to a `distilled` checkpoint.
5. **Confirm disk budget** — 100GB+ free recommended for models + cache.
6. **Auto-duration (2.5 only)**: decide whether to let the model predict
   clip length or supply an explicit duration override — don't assume
   auto-duration is active by default if working from a ported/adapted
   script.

## Output

A concrete local-inference command/config: checkpoint path, quantization
policy, text encoder path, sampler settings, and duration handling.
Diagnose failures (OOM, wrong output shape, encoder mismatch) via
[`skills/ltx-troubleshoot/SKILL.md`](../ltx-troubleshoot/SKILL.md).
