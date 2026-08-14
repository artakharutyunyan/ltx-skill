---
name: ltx-prompt
description: Compiles a single-clip scene into a production-ready LTX prompt, audio-visual timeline, and generation settings.
updated: 2026-08-14
---

# ltx-prompt

## Step 0 — choose a version

Before anything else, decide **2.3 or 2.5** (see
[`model-surface-matrix.md`](../../references/model-surface-matrix.md) §
"When to prefer which"). If the user hasn't said and there's no strong
reason either way, ask — don't pick silently. State whichever default you
use out loud if you do have to pick.

## Step 1 — narrative vs. functional

- Narrative (a scene with a subject and a dramatic/emotional turn) → run
  [`directors-read.md`](../../references/directors-read.md)'s ten
  elements before writing anything.
- Functional (product shot, UI demo, texture loop) → skip straight to
  [`prompt-grammar.md`](../../references/prompt-grammar.md)'s structure.
  Do not invent dramatic content to fill Director's Read slots for a
  functional request.

## Step 2 — references, if any

If the user supplied any image/video/audio reference, route through
[`skills/ltx-reference-workflow/SKILL.md`](../ltx-reference-workflow/SKILL.md)
first — every reference needs exactly one owned dimension before you
write the prompt around it.

## Step 3 — build the audio-visual timeline

Any clip with dialogue, music, or Foley: build the event timeline from
[`audio-video-sync.md`](../../references/audio-video-sync.md) before
writing prose. Silent/ambient-only clips state that explicitly.

## Step 4 — compile

Follow [`prompt-grammar.md`](../../references/prompt-grammar.md)'s four-part
structure: subject+action, camera, light/environment, sound. One visible
beat per clip — if the brief has more than one, that's
[`skills/ltx-sequence/SKILL.md`](../ltx-sequence/SKILL.md), not a longer
single prompt.

## Step 5 — settings and validation

Pick tier (fast/distilled/dev/pro) per
[`capability-map.md`](../../references/capability-map.md)'s tier table,
and surface (`skills/ltx-api`, `skills/ltx-comfyui`, or `skills/ltx-local`).
Validate the compiled prompt + settings against
`schemas/prompt-spec.schema.json` (run `scripts/prompt_lint.py` on the
prompt text itself — it flags adjective-stacking, missing sound field, and
multi-beat cramming).

## Output shape

```json
{
  "version": "2.3",
  "prompt": "...",
  "timeline": [ { "time": "0-2s", "visual": "...", "camera": "...", "dialogue": null, "sound": "..." } ],
  "tier": "pro",
  "surface": "api"
}
```

Hand this to the chosen surface skill to produce the final compiled
request/workflow.
