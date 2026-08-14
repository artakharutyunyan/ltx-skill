---
name: ltx-comfyui
description: Builds and validates a ComfyUI workflow graph for local LTX generation, for either the 2.3 or 2.5 line.
updated: 2026-08-14
---

# ltx-comfyui

## When to use

Local GPU, want a reusable/inspectable workflow graph, LoRA stacking, or
IC-LoRA control modes (union control, motion tracking, HDR, Dub-It, pixel
upscaling — 2.3-era, not yet confirmed on 2.5).

## Steps

1. **Confirm version** — 2.3 and 2.5 use different node packages and
   folder layouts (single-file vs. component-based weights). See
   [`comfyui-workflows.md`](../../references/comfyui-workflows.md). Don't
   mix a 2.3 checkpoint into a 2.5-shaped workflow graph or vice versa.
2. **Confirm hardware fit** against
   [`local-hardware-profiles.md`](../../references/local-hardware-profiles.md)
   before building the graph — VRAM, GPU generation (FP8 needs RTX
   40-series+), and required companion files (VAE for 2.3, dual VAE
   decoders + Gemma 4 encoder for 2.5).
3. **Start from an official template on 2.5** — it shipped first-party
   workflow templates on release day; don't hand-build a 2.5 graph from
   2.3-era node assumptions.
4. **Select workflow type** (T2V/I2V/V2V/T2A/IC-LoRA variant) per
   [`comfyui-workflows.md`](../../references/comfyui-workflows.md)'s
   supported-workflow table for the chosen version.
5. **Validate before loading**: `scripts/validate_comfy_workflow.py
   <workflow.json> --version {2.3,2.5}` checks file/node consistency and
   that the graph doesn't mix single-file and component-based references.
   It cannot verify files exist on your disk — that's a ComfyUI-load-time
   concern.
6. **Diagnose load failures** (missing node, missing model path) via
   [`skills/ltx-troubleshoot/SKILL.md`](../ltx-troubleshoot/SKILL.md).

## Output

A validated workflow JSON, ready to load into ComfyUI, plus the model/
file checklist the user needs to have in place before running it.
