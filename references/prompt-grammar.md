---
updated: 2026-08-14
---

# Prompt Grammar

Structure for compiling a Director's Read (or a functional brief) into an
actual LTX-2.3 prompt string plus its paired generation settings.

## Shape

A compiled prompt has four parts, in order. Omit a part explicitly (state
"no dialogue," "static camera") rather than leaving it unaddressed —
LTX fills silence with model defaults you didn't choose.

```
[SUBJECT + ACTION]. [CAMERA]. [LIGHT/ENVIRONMENT]. [SOUND].
```

1. **Subject + action** — concrete noun phrases and a verb, not
   adjectives. "A woman lowers her hands and goes still," not "a woman
   looking peaceful."
2. **Camera** — shot size, angle, and one move (or explicitly "static").
   See [`ltx-camera` skill](../skills/ltx-camera/SKILL.md) for vocabulary.
3. **Light/environment** — real light sources and materials, not mood
   words. "Soft window light from screen-left" beats "moody lighting."
4. **Sound** — dialogue (quoted, with a speaker if more than one person is
   in frame), then ambience/Foley, then explicit music-or-not. See
   [`audio-video-sync.md`](audio-video-sync.md) for multi-event timelines.

## Rules

- **One visible beat per short clip.** LTX-2.3 clips run short (seconds,
  not minutes — see
  [`model-surface-matrix.md`](model-surface-matrix.md) for current
  duration limits per tier). Cramming three story beats into one clip
  produces a rushed, unreadable result; split into a sequence instead
  (`skills/ltx-sequence/SKILL.md`).
- **No adjective stacking.** "Cinematic, epic, beautiful, dramatic" in a
  single prompt does not compound — it dilutes. Prefer one precise
  camera/light instruction over four mood adjectives.
- **State silence explicitly.** "No score, room tone only" is a real
  instruction; an empty sound field is not the same thing.
- **Quote dialogue exactly.** Unquoted paraphrase ("she says something
  reassuring") produces unpredictable lip movement and pacing; quote the
  actual line.
- **Don't describe the model, describe the world.** "8K, hyperrealistic,
  award-winning" describes nothing actionable. Prefer real materials,
  real light sources, real camera behavior.

## Functional / non-narrative prompts

Product shots, UI demos, texture loops, and similar requests skip
[`directors-read.md`](directors-read.md) and go straight to this
structure, with subject+action reduced to the literal function ("the
product rotates 360° on a turntable, matte grey background") and sound
usually stated as absent ("no dialogue, no music, silent or minimal room
tone").

## Negative space

LTX-2.3 does not support a reliable dedicated negative-prompt field the
way some image models do — steer via positive, specific description
instead of listing what to avoid. If a specific unwanted artifact keeps
recurring, that's a `skills/ltx-troubleshoot/SKILL.md` case, not something
to fix by prompt negation. Verify current negative-prompt support in
`references/model-surface-matrix.md` before assuming otherwise — this is
a common feature to change between minor releases.
