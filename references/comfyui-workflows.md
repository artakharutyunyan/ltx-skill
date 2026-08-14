---
updated: 2026-08-14
verified: 2026-08-14
---

# ComfyUI Workflows

Covers both the 2.3 and 2.5 lines — they use **different node packages
and folder layouts** at time of writing. Don't assume a 2.3 workflow JSON
loads correctly against 2.5 weights, or vice versa.

Sources: github.com/Lightricks/ComfyUI-LTXVideo,
comfyui-wiki.com/en/news/2026-08-11-ltx-2-5-open-weights-release, fetched
2026-08-14. Node names and folder layout reflect these sources at fetch
time — confirm against the installed package version before wiring a
workflow, since ComfyUI custom node packages iterate quickly, and the 2.5
integration is three days old at time of writing.

## Install

Install via ComfyUI Manager, searching "LTXVideo" — the package ships
custom nodes under the **LTXVideo** node category and covers both lines.
2.5 additionally ships **official first-party workflow templates** as of
its 2026-08-11 release day — prefer those as a starting point over
hand-building a 2.5 graph from 2.3-era node knowledge.

## Required folder layout — 2.3 (single-file)

```
COMFYUI_ROOT_FOLDER/
└── models/
    ├── checkpoints/                                    # LTX-2.3 checkpoint (see local-hardware-profiles.md)
    ├── loras/                                          # LoRA files (IC-LoRA, camera-motion, etc.)
    ├── latent_upscale_models/                          # spatial/temporal upscalers
    └── text_encoders/
        └── gemma-3-12b-it-qat-q4_0-unquantized/         # Gemma 3 text encoder for the 2.3 line
```

`taeltx2_3.safetensors` (VAE) is required for every 2.3 workflow type
below — verify it's present before troubleshooting anything else.

## Required folder layout — 2.5 (component-based)

```
COMFYUI_ROOT_FOLDER/
└── models/
    ├── diffusion_models/                                        # ltx-2.5-22b-{dev,distilled}-transformer-bf16.safetensors
    ├── loras/
    ├── latent_upscale_models/                                   # spatial/temporal upscalers for the 4K HDR path
    ├── vae/                                                     # dual VAE decoders (diffusion + convolutional)
    └── text_encoders/
        └── gemma4-12b-with-proj-ltx-2.5-bf16.safetensors        # Gemma 4 text encoder for the 2.5 line
```

2.5 has no single-file checkpoint equivalent to 2.3's `taeltx2_3.safetensors`
— it ships **dual VAE decoders** as separate component files. Confirm the
exact target subfolder against whichever official 2.5 workflow template
you start from; component-based layouts are newer and more likely to
shift between package versions than 2.3's.

## Notable custom nodes (2.3-era package)

| Node | Purpose |
|---|---|
| `LTXVAudioOnlyModel` | Load the model for audio-only generation |
| `LTXVAudioOnlyEmptyVideoLatent` | Empty video latent placeholder for audio-only runs |
| `LTXVConcatAVLatent` | Concatenate audio and video latents for joint decode |
| `LTXVAudioVAEDecode` | Decode audio latent to waveform |
| `LTXVHDRDecodePostprocess` | HDR-aware decode/postprocess pass |

The package includes additional latent, conditioning, guide, mask, and
sampling nodes (`easy_samplers.py`, `guide.py`, `masks.py`, `iclora.py`,
`latents.py`, `tiled_sampler.py` in the source) not individually listed
here — inspect the installed node menu under "LTXVideo" rather than
treating this table as exhaustive. 2.5's official templates may add
multishot- and auto-duration-specific nodes not covered by this table;
this reference has not yet been re-verified against a 2.5 template.

## Supported workflow types

| Workflow | 2.3 | 2.5 |
|---|---|---|
| Text-to-video (T2V) | base and distilled checkpoints | official template, native multishot + auto-duration |
| Image-to-video (I2V) | base and distilled checkpoints | official template |
| Video-to-video (V2V) | detailing/refinement pass | not yet confirmed — check current templates |
| Text-to-audio (T2A) | via `LTXVAudioOnly*` nodes | not yet confirmed — check current templates |
| IC-LoRA: Union Control | depth + edge structural control | not yet confirmed |
| IC-LoRA: Motion Tracking | match motion from a reference video | not yet confirmed |
| IC-LoRA: HDR generation | wide dynamic range output | native 4K HDR path (no IC-LoRA needed per release notes) |
| IC-LoRA: Dub-It | speech synthesis / re-dub over existing video | not yet confirmed |
| IC-LoRA: Pixel Spatial Upscaling | 2x and 4x upscale workflows | separate upscaler component files (see local-hardware-profiles.md) |

"Not yet confirmed" means: not established in the sources checked for
this file, not "unsupported" — check the current ComfyUI-LTXVideo repo
and 2.5 template set directly rather than assuming either way.

## Validating a workflow before running it

Use `scripts/validate_comfy_workflow.py <workflow.json> --version {2.3,2.5}`
before loading a workflow graph into ComfyUI. It checks (offline, no
ComfyUI required):

- every referenced checkpoint/LoRA/VAE/encoder file is declared and named
  consistently with the layout for the selected version,
- required nodes (per workflow type) are present,
- no node references an output that doesn't exist upstream,
- the workflow doesn't mix 2.3 single-file and 2.5 component-based model
  references.

It does not verify the files actually exist on disk (it has no visibility
into your ComfyUI install) — it validates the workflow JSON's internal
consistency. Missing-file and missing-node errors at ComfyUI load time are
a `skills/ltx-troubleshoot/SKILL.md` case.
