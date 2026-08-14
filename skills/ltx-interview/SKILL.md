---
name: ltx-interview
description: Turns a vague idea into a focused creative brief and routes to the right next skill.
updated: 2026-08-14
---

# ltx-interview

## When to use

The request lacks a concrete subject, setting, camera/blocking direction,
or sound intent — see the root [`SKILL.md`](../../SKILL.md) fast-lane
check. Do not run this for requests that already pass the fast lane; ask
directly instead of interviewing someone who's already given you enough.

## Questions to ask (only the ones you actually need)

Ask as few as possible — batch related questions, don't interrogate.

1. **Subject and setting** — who/what, where. (Required if missing.)
2. **One visible beat** — what happens, concretely, in this clip. (Required.)
3. **Sound intent** — dialogue, ambience-only, or explicit near-silence?
   (Required — never leave this unasked; see
   [`audio-video-sync.md`](../../references/audio-video-sync.md).)
4. **Single clip or a story** — determines the next skill.
5. **Surface/version preference**, if not stated — API, ComfyUI, or local;
   2.3 or 2.5. Skip this question if the user has no preference; default
   selection happens downstream in `ltx-prompt` step 0, not here.
6. **References available** — any images/video/audio to use? If yes,
   don't ask their role yet — that's `ltx-reference-workflow`'s job.

## Do not

- Do not invent narrative content to fill gaps — ask, or state the
  assumption explicitly and let the user correct it.
- Do not run the full [`directors-read.md`](../../references/directors-read.md)
  ten-element pass here — that belongs in `ltx-prompt`/`ltx-sequence` once
  you have enough to work with.

## Output

A short brief (subject, setting, beat, sound intent, single/sequence,
surface/version if stated, references if any) plus a routing decision:

| Answer to Q4 | Route to |
|---|---|
| Single clip | [`skills/ltx-prompt/SKILL.md`](../ltx-prompt/SKILL.md) |
| Multi-clip story | [`skills/ltx-sequence/SKILL.md`](../ltx-sequence/SKILL.md) |

If the request implicates a real person, brand, or copyrighted character
at any point in the interview, route to
[`skills/ltx-safety/SKILL.md`](../ltx-safety/SKILL.md) before continuing.
