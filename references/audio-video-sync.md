---
updated: 2026-08-14
---

# Audio-Video Sync

LTX-2.3 generates video and audio **jointly, in one diffusion pass** —
audio isn't dubbed on afterward. That makes explicit event-timeline
planning the single highest-leverage technique for controlling it, and
it's why this reference is separate from the general
[`prompt-grammar.md`](prompt-grammar.md).

## The event timeline

Before compiling any prompt with dialogue, music, or Foley, lay out the
clip as a timeline of paired visual/audio events:

| Time | Visual event | Camera | Dialogue | Sound |
|---|---|---|---|---|
| 0–2s | Woman enters frame | Locked medium shot | — | Door latch, room tone |
| 2–5s | She sees the letter | Slow push-in | "You came back." | Paper movement |
| 5–8s | Hand lowers | Camera settles | — | Room becomes quiet |

Compile this into prose for the actual prompt (LTX takes a prompt string,
not a table), but build the table first — it's what prevents audio events
from being an afterthought bolted onto a visual description.

## Sync rules

- **A line of dialogue implies a mouth in frame.** If the speaker isn't
  visible (off-screen line, voiceover), say so explicitly — otherwise the
  model may generate lip movement inconsistent with an off-screen
  delivery.
- **One dialogue line per short clip**, generally. Multiple exchanges in
  a few seconds compress badly; split into a sequence.
- **Silence is a sound design choice, not an absence of one.** Always
  state one of: dialogue, ambience-only, or explicit near-silence. Don't
  leave the sound field blank.
- **Music competes with dialogue for salience.** If both are present, say
  which dominates ("dialogue forward, music low and non-intrusive") —
  don't just list both and hope for balance.
- **Foley should attach to a visible action.** "Paper movement" pairs
  with a visible hand/page action in the same beat; free-floating Foley
  with no visual anchor is harder for the model to place correctly.

## Audio-only and video-only modes

LTX-2.3's ComfyUI package exposes a dedicated audio-only path
(`LTXVAudioOnlyModel` / `LTXVAudioOnlyEmptyVideoLatent`) for generating
sound design or dialogue without a paired video generation — useful for
scoring an already-accepted visual take. See
[`comfyui-workflows.md`](comfyui-workflows.md). The hosted API's
audio-to-video mode runs the opposite direction: audio input drives video
generation, currently 1080p-only on the `pro` tier — see
[`model-surface-matrix.md`](model-surface-matrix.md) for current limits.

## Troubleshooting cross-modal conflicts

If a take's audio and video don't sync (lip movement mismatched, Foley
timed to the wrong frame), that's a
[`skills/ltx-troubleshoot/SKILL.md`](../skills/ltx-troubleshoot/SKILL.md)
case. Common causes: dialogue line too long for the clip duration, more
than one implied speaker in frame without disambiguation, or a sound event
with no visual anchor.
