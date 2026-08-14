---
name: ltx-characters
description: Keeps a recurring character's identity, wardrobe, and voice consistent across multiple clips.
updated: 2026-08-14
---

# ltx-characters

## When to use

A character appears in more than one clip within a sequence
([`skills/ltx-sequence/SKILL.md`](../ltx-sequence/SKILL.md) or
[`skills/ltx-continuation/SKILL.md`](../ltx-continuation/SKILL.md)), or
the user supplies a reference asset meant to lock a character's identity.

## The identity lock

For each recurring character, decide up front and record in project state
(`schemas/project-state.schema.json`):

- **Identity owner** — which single reference asset (if any) defines
  face/body identity. See
  [`skills/ltx-reference-workflow/SKILL.md`](../ltx-reference-workflow/SKILL.md)
  — identity is one of the controlled dimensions that must have exactly
  one owner.
- **Wardrobe state** — current outfit, and whether/when it's allowed to
  change (an intentional costume change vs. an accidental drift).
- **Voice** — if the character speaks across clips, whether voice
  consistency is being tracked via an audio reference or left to the
  model's default per-generation choice.

## Rules

- **Don't re-derive identity from scratch each clip.** Reuse the same
  identity-owning reference (or the same textual identity description,
  applied consistently) across every clip the character appears in.
- **A costume change must be a decision, not a side effect.** If
  continuation from an observed frame shows a different outfit than
  planned, that's the new canon (see
  [`sequence-state.md`](../../references/sequence-state.md)) — but flag
  it, don't silently absorb it.
- **Multiple characters in one clip** each need their own owned
  dimensions — don't let two character references both compete to define
  "identity" without a clear per-character split.

## Output

An identity-lock record per character, feeding into project state and
into every subsequent `ltx-prompt` / `ltx-continuation` call for that
sequence.
