---
name: ltx-motion
description: Blocking and physical-performance direction — how the subject moves, distinct from how the camera moves.
updated: 2026-08-14
---

# ltx-motion

## When to use

Compiling the subject+action portion of a prompt when movement/performance
is the main content, or when a take's motion came out wrong (wrong speed,
wrong path, disconnected from the emotional beat) — see
[`skills/ltx-troubleshoot/SKILL.md`](../ltx-troubleshoot/SKILL.md) if it's
a repair rather than a fresh compile.

## Separate blocking from camera

Blocking (subject motion) and camera motion are independent decisions —
don't conflate "she walks toward camera" (blocking) with "push-in"
(camera); state both if both are happening, and be explicit when only one
is.

## What to specify

- **Path** — where the subject starts and ends, and the shape of the
  movement between (straight line, arc, pause-then-continue).
- **Speed/quality** — not just "she walks" but "she walks quickly, stops
  short" — motion quality carries as much information as the action
  itself.
- **The visible-suppressed-behavior element** (see
  [`directors-read.md`](../../references/directors-read.md) element 8) is
  usually a motion detail: a hand that almost reaches and doesn't, a step
  that starts and stops.
- **Endpoint pose**, precisely — this is what
  [`first-last-frame.md`](../../references/first-last-frame.md) and
  [`skills/ltx-continuation/SKILL.md`](../ltx-continuation/SKILL.md) will
  need if this clip continues into another.

## IC-LoRA motion tracking (2.3, local/ComfyUI)

For motion that needs to precisely match a reference video (not just be
described), route to `skills/ltx-comfyui/SKILL.md`'s Motion Tracking
IC-LoRA workflow rather than trying to describe complex choreography in
prose — see
[`comfyui-workflows.md`](../../references/comfyui-workflows.md). Confirmed
on 2.3; not yet confirmed on 2.5.

## Rules

- One clear motion arc per clip — don't cram a walk, a turn, and a
  gesture into one short clip; split into a sequence if needed.
- Motion should serve the beat's function (element 1 of Director's Read),
  not exist as decoration.
