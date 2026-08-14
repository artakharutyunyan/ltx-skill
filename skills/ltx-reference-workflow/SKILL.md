---
name: ltx-reference-workflow
description: Assigns exactly one controlled dimension per reference asset (image/video/audio) — the single highest-leverage rule in this package.
updated: 2026-08-14
---

# ltx-reference-workflow

## The one rule

**Every reference asset gets exactly one owned dimension.** Never let two
references compete to define the same thing (e.g. two images both trying
to define "identity," or an image and a video both trying to define
"environment"). Ambiguous ownership is the most common cause of
muddled, inconsistent generations when references are involved.

## Controlled dimensions

| Dimension | What it locks |
|---|---|
| Identity | Face/body of a specific character |
| Wardrobe | Specific outfit/costume |
| Environment | Location, set dressing |
| Motion | A specific movement/choreography to match (via video reference, often IC-LoRA — see [`ltx-motion`](../ltx-motion/SKILL.md)) |
| Style | Visual/color treatment |
| Audio timbre | A specific voice or instrument sound |

## Steps

1. **List every reference asset** the user supplied, with its type
   (image/video/audio).
2. **Assign one dimension per asset.** If two assets seem to want the
   same dimension, ask the user which one wins, or whether they're
   actually meant for different dimensions than assumed (e.g. one image
   is really about wardrobe, not identity).
3. **State the transfer boundary explicitly in the prompt or request.**
   E.g.: "identity from reference image 1; environment from reference
   image 2; everything else generated fresh." Don't leave the model to
   infer which parts of a reference should transfer.
4. **Cap reference count per current limits** — verify against
   [`model-surface-matrix.md`](../../references/model-surface-matrix.md);
   reference-count ceilings differ by surface and are exactly the kind of
   fact that shifts between releases.

## Output

A reference table (asset → dimension → transfer note) that gets attached
to the compiled prompt/request in `skills/ltx-prompt`,
`skills/ltx-api`, `skills/ltx-comfyui`, or `skills/ltx-local`.
