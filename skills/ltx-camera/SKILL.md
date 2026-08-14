---
name: ltx-camera
description: Camera vocabulary — shot size, angle, and move — for compiling into a prompt's CAMERA field.
updated: 2026-08-14
---

# ltx-camera

## When to use

Compiling the CAMERA field of a prompt ([`prompt-grammar.md`](../../references/prompt-grammar.md)),
or a request that's specifically about camera language.

## Vocabulary

**Shot size:** extreme close-up, close-up, medium close-up, medium,
medium wide, wide, extreme wide.

**Angle:** eye level, low angle, high angle, overhead, Dutch/canted.

**Move (pick at most one primary move per short clip):** static/locked,
push-in, pull-out, pan (left/right), tilt (up/down), handheld, tracking
(follows subject laterally), dolly, crane/boom, whip pan (use sparingly —
strong stylistic signal).

## Rules

- **One primary move per clip.** "Slow push-in that settles" is a
  complete instruction; "push-in while panning and tilting" fights itself
  in a short clip.
- **State when a move starts and settles**, not just that it happens —
  "push-in settling when her hands stop" ties the camera to the dramatic
  beat (see [`directors-read.md`](../../references/directors-read.md)).
- **"Static" is a real choice, not a default to fall back on when unsure.**
  State it explicitly when intended.
- **Don't stack cinematography adjectives** ("dynamic," "cinematic
  handheld") in place of a concrete move — name the actual move.
- **Lens language is optional and easy to overuse.** "35mm" or "shallow
  depth of field" can help, but isn't a substitute for shot size + angle
  + move, which do more of the actual work.

## Output

A single CAMERA clause: shot size + angle + move (+ optional lens),
tied to when in the timeline the move happens if relevant. Feeds directly
into [`prompt-grammar.md`](../../references/prompt-grammar.md)'s
structure.
