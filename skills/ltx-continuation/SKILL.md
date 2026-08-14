---
name: ltx-continuation
description: Builds the next clip in a sequence from the observed end-state of the last accepted take, not the original plan.
updated: 2026-08-14
---

# ltx-continuation

## When to use

An accepted take exists and the next clip in a sequence needs to be
planned — never for the first clip of a sequence (that's
[`skills/ltx-sequence/SKILL.md`](../ltx-sequence/SKILL.md)).

## Steps

1. **Extract the actual last frame** of the accepted take — see
   [`first-last-frame.md`](../../references/first-last-frame.md). Use
   `scripts/compile_api_request.py --mode extend` or the ComfyUI
   frame-extraction step; don't eyeball a frame from a video player.
2. **Read observed end-state**, not the plan: position, pose, wardrobe,
   props, lighting/time-of-day, last line of dialogue. If the accepted
   take diverged from what was planned, the divergence wins — update the
   story spine to match reality, don't force the next clip back onto the
   original plan.
3. **Check identity/wardrobe locks** are still correctly assigned per
   [`skills/ltx-characters/SKILL.md`](../ltx-characters/SKILL.md) — a
   costume change should be intentional, not a side effect of continuing
   from a slightly-off frame.
4. **Compile** via [`skills/ltx-prompt/SKILL.md`](../ltx-prompt/SKILL.md),
   using the extracted frame as an I2V reference and the observed
   end-state as the new clip's starting point.
5. **Update project state** with the new clip once it's accepted — this
   clip's observed end becomes the input to the *next* continuation.

## Common mistake this skill exists to prevent

Continuing from "what Clip 03 was supposed to end with" instead of "what
Clip 03's accepted take actually shows" — this is the single most common
continuity break in multi-clip work. If you're not sure which one you're
looking at, re-extract the frame rather than guessing.
