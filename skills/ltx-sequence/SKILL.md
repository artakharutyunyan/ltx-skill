---
name: ltx-sequence
description: Plans a multi-clip story — story spine, continuity ledger, and the first clip's prompt.
updated: 2026-08-14
---

# ltx-sequence

## When to use

The brief spans more than one clip, or 2.5's native multishot capability
doesn't cleanly fit (very long story, or clips that need independent
review/retake between beats — multishot generates all shots in one call,
which means no per-shot retake).

## Steps

1. **Story spine** — list the clips as a sequence of beats, each with a
   one-line function (see
   [`directors-read.md`](../../references/directors-read.md) element 1).
   Don't write full prompts yet — just the spine.
2. **Initialize project state** — per
   [`sequence-state.md`](../../references/sequence-state.md) and
   `schemas/project-state.schema.json`: identity locks (hand off to
   [`skills/ltx-characters/SKILL.md`](../ltx-characters/SKILL.md) if a
   character recurs), starting canon (nothing accepted yet), version/tier
   defaults for the sequence.
3. **Compile Clip 01** — hand off to
   [`skills/ltx-prompt/SKILL.md`](../ltx-prompt/SKILL.md) for the first
   clip only. Do not pre-compile every clip's prompt up front — later
   clips depend on the *observed* end-state of earlier accepted takes,
   which doesn't exist yet.
4. **After Clip 01 is accepted** — hand off to
   [`skills/ltx-continuation/SKILL.md`](../ltx-continuation/SKILL.md) for
   Clip 02 onward.

## 2.5 multishot as an alternative

If the story is short (a handful of beats, one continuous scene) and per-
shot retake isn't needed, consider 2.5's native multishot mode instead of
a hand-planned sequence — it generates multiple shots in one call. Route
to `skills/ltx-api/SKILL.md` or `skills/ltx-comfyui/SKILL.md` with
`version: 2.5` and note the multishot beats in one compiled request rather
than building a full `project-state` ledger for something that doesn't
need per-clip continuity tracking.

## Rules

- Continuity advances from observed footage, never planned footage (see
  [`sequence-state.md`](../../references/sequence-state.md)).
- Keep the spine visible to the user as it evolves — don't silently
  deviate from it without flagging the change and why.
