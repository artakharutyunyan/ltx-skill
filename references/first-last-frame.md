---
updated: 2026-08-14
---

# First/Last Frame Planning

Image-to-video (I2V) and clip-to-clip continuation both hinge on a single
frame doing a lot of work. This reference covers how to pick and use it.

## Choosing a first frame (I2V)

- Prefer a frame with the subject already in the intended starting pose —
  I2V respects the input frame's composition strongly; don't expect the
  model to "walk into" a very different starting position within the
  first second.
- Match lighting direction in the reference frame to what you're asking
  for in the prompt. A conflict here (frame lit from the left, prompt
  says "lit from the right") produces inconsistent results, not a
  blended compromise.
- If the reference frame includes elements you don't want animated
  (background text, a second figure), say so explicitly in the prompt —
  I2V doesn't infer "ignore this" on its own.

## Extracting a last frame (for continuation)

When continuing from an accepted take, extract the actual final frame of
that take — not a nearby frame, not a frame from the plan — and use it as
the next clip's I2V reference. This is the mechanical form of the
[`sequence-state.md`](sequence-state.md) rule: continuity comes from
observed footage, not intent.

Use `scripts/compile_api_request.py --mode extend` (API surface) or the
frame-extraction step in `skills/ltx-comfyui/SKILL.md` (local surface) —
do not eyeball a frame from a video player and re-encode it manually if an
extraction path exists, since manual re-encoding can introduce color-space
or compression artifacts that compound across a sequence.

## When first/last frame planning isn't enough

Some continuations need more than a single anchor frame — e.g. carrying
forward a camera move that was still resolving, or matching a partially
completed gesture. In those cases, note the specific in-progress element
explicitly in the next clip's prompt ("continues the push-in that was
still moving at the cut") rather than relying on the frame alone to imply
it.
