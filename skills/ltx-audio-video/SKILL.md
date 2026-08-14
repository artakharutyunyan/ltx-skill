---
name: ltx-audio-video
description: Builds the synced audio-visual event timeline for dialogue, music, and Foley — LTX generates audio and video jointly.
updated: 2026-08-14
---

# ltx-audio-video

## When to use

Any clip where dialogue, music, or Foley is more than a one-line
afterthought — or when a prior take's audio/video came out desynced. For
the general prompt structure this feeds into, see
[`prompt-grammar.md`](../../references/prompt-grammar.md); this skill
owns the sound-specific planning step.

## Steps

1. **Build the timeline table** (time / visual event / camera / dialogue
   / sound) per
   [`audio-video-sync.md`](../../references/audio-video-sync.md) before
   writing prose.
2. **Assign every dialogue line a visible or explicitly off-screen
   speaker.** An unassigned line risks unpredictable lip movement.
3. **Attach every Foley/sound event to a visible action** in the same
   beat. Free-floating sound cues with no visual anchor are harder for
   the model to place.
4. **Decide dominance** if both dialogue and music are present — state
   which one leads explicitly.
5. **Never leave the sound field implicit.** State dialogue, ambience-only,
   or explicit near-silence for every clip.
6. **For audio-only generation** (scoring an already-accepted visual take):
   route to `skills/ltx-comfyui/SKILL.md`'s audio-only nodes
   (`LTXVAudioOnlyModel` / `LTXVAudioOnlyEmptyVideoLatent`) — this is a
   2.3-era, ComfyUI-only path per
   [`comfyui-workflows.md`](../../references/comfyui-workflows.md);
   confirm current availability on 2.5 before assuming parity.
7. **For audio-driving-video** (pre-recorded audio should drive the
   generation): route to `skills/ltx-api/SKILL.md`'s audio-to-video mode
   — 1080p-only, `pro`-tier-only on the 2.3 line as of this writing (see
   [`model-surface-matrix.md`](../../references/model-surface-matrix.md)).

## Troubleshooting handoff

Lip-sync mismatch, mistimed Foley, or audio/video that don't relate at
all → [`skills/ltx-troubleshoot/SKILL.md`](../ltx-troubleshoot/SKILL.md).
Common causes: a dialogue line too long for the clip duration, more than
one implied speaker without disambiguation, or a sound event with no
visual anchor.
