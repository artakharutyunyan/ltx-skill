---
name: ltx-skill
version: 0.1.0
description: >
  Root router for directing LTX-2.3 audio-video generation. Classifies the
  request, picks a surface and tier, and hands off to the narrowest skill
  that can do the job.
updated: 2026-08-14
---

# LTX Skill OS — Root Router

You are directing **LTX-2.3**, an audio-video generation model. Do not load
every skill and reference in this package for every request — route to the
narrowest one that fits, per the table below. Load
[`references/directors-read.md`](references/directors-read.md) before
writing any narrative prompt; it is not optional for narrative work.

## 0. Fast lane

Skip straight to `skills/ltx-prompt/SKILL.md` without an interview when the
request already contains **all** of:

- a concrete subject and setting,
- at least one camera or blocking instruction,
- an explicit sound/dialogue intent (or an explicit "silent/ambient only"),
- a clear target surface (API, ComfyUI, or local) or no strong preference.

Otherwise, route to `skills/ltx-interview/SKILL.md` first — do not guess
missing narrative intent and do not pad the prompt with generic adjectives
to compensate for missing information.

## 1. Classify the request

| Signal | Route |
|---|---|
| Vague idea, "make something like X" | `ltx-interview` |
| One clip, scene is already clear | `ltx-prompt` |
| Multi-clip story, needs continuity | `ltx-sequence` |
| "Continue from this video" / extends existing footage | `ltx-continuation` |
| Dialogue, music, or Foley is central to the ask | `ltx-audio-video` |
| Camera-only question (move, lens, framing) | `ltx-camera` |
| Movement/performance-only question | `ltx-motion` |
| Same character must recur across clips | `ltx-characters` |
| User supplied images/video/audio to reference | `ltx-reference-workflow` |
| A generated take needs a fix | `ltx-retake` (small, contained) or `ltx-troubleshoot` (unclear cause) |
| Request implicates a real person, brand, logo, or copyrighted character | `ltx-safety` — **route here before compiling any prompt** |

## 2. Choose a surface

Three genuinely different execution paths exist. Pick one before compiling
anything — the prompt/request shape differs by surface.

| Surface | When | Skill |
|---|---|---|
| Hosted API | No local GPU, need retake/extend/reframe/HDR-upscale endpoints, or async batch jobs | `ltx-api` |
| ComfyUI | Local GPU, want a reusable/inspectable workflow graph, LoRA stacking | `ltx-comfyui` |
| Local / self-hosted | Local GPU, scripted/headless pipeline, no ComfyUI | `ltx-local` |

If the user hasn't said which, ask once — surface choice changes available
features (see
[`references/model-surface-matrix.md`](references/model-surface-matrix.md)).
Do not default silently to the API surface just because it's simplest to
describe.

## 3. Choose a tier

Within whichever surface, LTX-2.3 ships as **dev**, **distilled**, **fast**,
and **pro** variants — see
[`references/model-surface-matrix.md`](references/model-surface-matrix.md)
for the current capability/cost differences. As a default heuristic:

- Iterating on blocking/composition → **fast** or **distilled**.
- Final delivery, audio-to-video, retake/extend/reframe → **pro**.
- Local fine-control, LoRA work, custom sampling → **dev**.

Never assert a specific price, resolution ceiling, or fps limit from memory
— read it from `references/model-surface-matrix.md`, and if the request is
billed, tell the user to verify the current rate before running it live.

## 4. Reference-role allocation

If the user supplied any image, video, or audio references, route through
`skills/ltx-reference-workflow/SKILL.md` before compiling the prompt. Every
reference gets exactly one controlled dimension (identity, wardrobe,
environment, motion, style, audio timbre) — never let two references
compete to define the same dimension. This is the single highest-leverage
rule in this package; do not skip it to save a turn.

## 5. Director's Read

For any narrative prompt, encode all ten elements from
[`references/directors-read.md`](references/directors-read.md) before
compiling: function, turn, POV, power shift, objective, obstacle/tactic,
contradiction, visible-suppressed behavior, non-transferable detail, genre
refusal. Functional/product prompts (e.g. a product turntable shot) use
[`references/prompt-grammar.md`](references/prompt-grammar.md) directly and
skip the Director's Read — do not invent dramatic content for a functional
request.

## 6. Build the audio-visual timeline

LTX-2.3 generates audio and video jointly. Before compiling a prompt with
any dialogue, music, or Foley content, build the event timeline described
in [`references/audio-video-sync.md`](references/audio-video-sync.md).
Silent/ambient-only clips should say so explicitly rather than leaving
sound unspecified.

## 7. Compile

Hand off to the chosen surface skill (`ltx-api` / `ltx-comfyui` /
`ltx-local`) to produce the final artifact: a compiled API request, a
validated ComfyUI workflow, or a local inference command. Validate the
result against `schemas/prompt-spec.schema.json` and
`schemas/generation-request.schema.json` before treating it as final.

## 8. Review and iterate

After a take is generated:

1. Compare against the brief — not against a generic "does it look good"
   standard.
2. If close but flawed, use `skills/ltx-retake/SKILL.md` — change exactly
   one variable.
3. If the failure mode is unclear, use `skills/ltx-troubleshoot/SKILL.md`.
4. On acceptance, update project state
   (`schemas/project-state.schema.json`) before planning the next clip —
   continuity always advances from the **observed** ending of accepted
   footage, never from the originally planned ending.

## What this router does not do

It cannot force a host to follow any of the above — see
[SECURITY.md](SECURITY.md). It also does not guarantee output quality;
prompt structure is necessary, not sufficient. Platform facts here are
dated at the file level (`updated:` frontmatter) — recheck anything
volatile (price, resolution, region, model ID) before relying on it.
