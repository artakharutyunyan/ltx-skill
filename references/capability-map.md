---
updated: 2026-08-14
---

# Capability Map

What LTX (2.3 and 2.5) can do, independent of which surface runs it.
Cross-reference [`model-surface-matrix.md`](model-surface-matrix.md) for
which surface/version exposes which of these, and at what cost/limit.

| Capability | What it does | Typical use | Version |
|---|---|---|---|
| Text-to-video (T2V) | Generates video (+ audio) from a text prompt alone | New shot, no reference material | 2.3, 2.5 |
| Image-to-video (I2V) | Animates from a starting reference frame | Continuation, precise starting composition | 2.3, 2.5 |
| Audio-to-video (A2V) | Generates video driven by an audio input | Lip-synced dialogue to pre-recorded audio, music video beats | 2.3, 2.5 |
| Video-to-video (V2V) | Refines/restyles an existing video clip | Detail pass, style transfer on existing footage | 2.3 (2.5 not yet confirmed) |
| Text-to-audio (T2A) | Generates audio only, no video | Scoring an already-accepted visual take | 2.3 (2.5 not yet confirmed) |
| Retake | Regenerates a clip with one changed variable | Fixing a specific flaw without a full re-roll | 2.3, 2.5 |
| Extend | Continues a clip past its current end point | Lengthening an accepted take | 2.3, 2.5 |
| Reframe | Re-crops/re-composes an existing clip to a new aspect ratio | Repurposing a horizontal clip to vertical, etc. | 2.3, 2.5 |
| HDR upscale | Increases dynamic range / resolution of an existing clip | Delivery-quality pass on an accepted take | 2.3 (endpoint); 2.5 has this natively at generation time |
| IC-LoRA control modes | Structural control via LoRA (depth+edge union control, motion tracking) | Precise camera/motion matching to a reference | 2.3 (2.5 not yet confirmed) |
| **Native multishot scenes** | Multiple shots generated within one call, sequenced | Short multi-beat scenes without manual sequencing | **2.5 only** |
| **Auto-duration** | Model predicts clip length from the prompt instead of a fixed frame count | Avoids padding/truncation guesswork | **2.5 only** |

"Not yet confirmed" means not established in the sources checked for this
package (see `model-surface-matrix.md` sources), not "confirmed
unsupported" — check current docs rather than assuming either way,
especially for 2.5, which is three days old at time of writing.

## Model tiers (all surfaces)

| Tier | Character | Typical role |
|---|---|---|
| `fast` | Optimized for iteration speed | Blocking/composition exploration |
| `distilled` | Few-step (as low as 8 steps, CFG=1), quantizable to FP8 | Fast local iteration, lower VRAM |
| `dev` | Full, non-distilled checkpoint | Fine local control, LoRA training/inference |
| `pro` | Highest fidelity; only tier with A2V/retake/extend/reframe on the 2.3 hosted API as of this writing | Final delivery, audio-driven work |

Both 2.3 and 2.5 use this same four-tier naming, but which tier exposes
which feature differs by line — verify tier-to-feature mapping against
[`model-surface-matrix.md`](model-surface-matrix.md) before relying on
it, and note whether the request needs `2.3` or `2.5` explicitly (see
[`skills/ltx-prompt/SKILL.md`](../skills/ltx-prompt/SKILL.md) step 0).
