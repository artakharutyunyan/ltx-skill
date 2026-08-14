---
name: ltx-troubleshoot
description: Root-cause diagnosis for a take (or a setup) that isn't working, with a concrete repair lever.
updated: 2026-08-14
---

# ltx-troubleshoot

## When to use

The failure mode is unclear, multiple one-variable retakes haven't
converged (see [`skills/ltx-retake/SKILL.md`](../ltx-retake/SKILL.md)), or
the problem is a setup/load failure rather than a content flaw.

## Diagnostic routes

| Symptom | Likely cause | Repair lever |
|---|---|---|
| Generic, "AI-slop" looking output | Adjective-stacked prompt, missing Director's Read elements | Rewrite via [`directors-read.md`](../../references/directors-read.md) + [`prompt-grammar.md`](../../references/prompt-grammar.md) |
| Multiple things happening but none land | Too many beats crammed into one clip | Split into [`skills/ltx-sequence/SKILL.md`](../ltx-sequence/SKILL.md) |
| Lip movement doesn't match dialogue | Speaker not marked as visible/off-screen, or line too long for clip duration | Rebuild timeline via [`skills/ltx-audio-video/SKILL.md`](../ltx-audio-video/SKILL.md) |
| Foley/music mistimed or missing | No visual anchor for the sound event, or sound field left implicit | Same as above |
| Identity/wardrobe drifts between clips | No single owning reference for that dimension | [`skills/ltx-reference-workflow/SKILL.md`](../ltx-reference-workflow/SKILL.md) |
| Continuation clip doesn't match prior footage | Planned end-state used instead of observed end-state | [`skills/ltx-continuation/SKILL.md`](../ltx-continuation/SKILL.md) |
| ComfyUI: missing node error | Node package version mismatch, or 2.3/2.5 workflow mismatch | Re-check [`comfyui-workflows.md`](../../references/comfyui-workflows.md), re-run `scripts/validate_comfy_workflow.py` |
| ComfyUI/local: missing model path | File not in the expected version-specific folder | Re-check [`local-hardware-profiles.md`](../../references/local-hardware-profiles.md) folder layout |
| Local: OOM / crash | Checkpoint/quantization doesn't fit VRAM, or wrong sampler config for checkpoint type | [`skills/ltx-local/SKILL.md`](../ltx-local/SKILL.md) |
| API: unexpected 4xx/feature unavailable | Mode not available on chosen tier/version (e.g. A2V on `fast`) | Re-check [`model-surface-matrix.md`](../../references/model-surface-matrix.md) |
| Encoder/checkpoint mismatch error (local) | Gemma 3 used with a 2.5 checkpoint, or vice versa | [`skills/ltx-local/SKILL.md`](../ltx-local/SKILL.md) |

## Method

1. Name the specific symptom — not "it's bad," the actual mismatch
   between expected and observed.
2. Match against the table above; if nothing fits, ask what changed most
   recently (checkpoint version, prompt structure, surface) before
   guessing.
3. Apply exactly one repair lever, then re-generate as a
   `skills/ltx-retake/SKILL.md` one-variable change — don't rewrite
   everything at once, or you won't know what fixed it.
4. If the repair works, log it in the sequence's rejected-take record
   (see [`sequence-state.md`](../../references/sequence-state.md)) so the
   same diagnosis doesn't have to be redone later.
