---
updated: 2026-08-14
---

# Sequence Project State

For any story spanning more than one clip. State shape is defined
formally in [`../schemas/project-state.schema.json`](../schemas/project-state.schema.json);
this file explains the rules behind that shape.

## The core rule

**Continuity always advances from the observed ending of the last
accepted take — never from the originally planned ending.** If Clip 03
was planned to end with a character standing, but the accepted take shows
them sitting back down, Clip 04 starts from sitting. The plan does not
override the footage.

## What state to track

- **Canon vs. provisional.** Anything from an *accepted* take is canon.
  Anything from a plan, an outline, or a rejected/pending take is
  provisional and can change without triggering a continuity error.
- **Per-clip end-state.** Position, pose, wardrobe state, prop state,
  lighting/time-of-day, and last line of dialogue for each accepted clip —
  this is what the next clip's opening must match.
- **Identity locks.** Which reference asset(s) own which character's
  identity, wardrobe, and voice across the whole sequence (see
  [`skills/ltx-characters/SKILL.md`](../skills/ltx-characters/SKILL.md)
  and [`skills/ltx-reference-workflow/SKILL.md`](../skills/ltx-reference-workflow/SKILL.md)).
  Don't re-derive identity from scratch each clip.
- **Rejected-take log.** Keep a short reason for each rejected take (not
  just "bad") — it's what makes `skills/ltx-retake/SKILL.md`'s
  one-variable-at-a-time rule possible instead of re-rolling blind.

## Reconciling drift

If several clips have been generated informally without state tracking,
reconstruct state from the *last accepted* clip only — don't try to
average or reconcile across all prior clips. Ambiguity about what's canon
should be resolved by asking the user, not by picking whichever version is
more convenient to continue.

## Scene boundaries

A new scene (location/time-of-day change) resets blocking and prop state
but not identity/wardrobe locks unless the story explicitly changes them
(a costume change, aging, etc.). Don't silently reset a costume between
scenes just because the location changed.
