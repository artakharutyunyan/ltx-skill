# LTX Skill OS — Production Pipeline for LTX-2.3 / 2.5

A modular agent-skill package that teaches a compatible AI coding agent
(Claude Code, Codex, or similar) how to direct **LTX**, Lightricks'
open-weight audio-video generation model — both the **2.3** and **2.5**
checkpoint lines — across three execution surfaces: the hosted API, local
ComfyUI, and local/self-hosted inference.

This is **not** a video generator, SDK, or API wrapper. It is a knowledge
and validation package: skill files (Markdown) that route an agent through
interview → prompt compilation → generation → review → retake, plus schemas
and scripts that keep that package internally consistent.

> Loading this repository does not guarantee generation quality, and no
> host is required to obey every rule in it. See
> [`references/model-surface-matrix.md`](references/model-surface-matrix.md)
> for what is verified vs. field-observed, and
> [SECURITY.md](SECURITY.md) for trust boundaries.

## Why both 2.3 and 2.5

Both are live, separately-priced lines on Lightricks' hosted API as of
2026-08-14. **2.5** (released 2026-08-11) is newer — native multishot
scenes, auto-duration, native 4K HDR — but its tooling is three days old
at time of writing. **2.3** is the prior generation, still fully
supported, with more mature local/ComfyUI tooling (broader third-party
quantization coverage). This package routes between them explicitly
(`skills/ltx-prompt/SKILL.md` step 0) rather than picking one and hiding
the choice — see
[`references/model-surface-matrix.md`](references/model-surface-matrix.md)
for the full comparison and for the (separate, already-deprecated) bare
`ltx-2` tier being retired 2026-08-15.

## What makes LTX different from a text-to-video-only model

LTX generates **audio and video jointly**, in one pass, on both lines.
That changes the shape of the whole system relative to a video-only
model:

- A prompt is not just a visual description — it's a shared timeline of
  visual beats, dialogue, and sound events that have to land in sync.
- There are three genuinely different ways to run it (API, ComfyUI, local
  checkpoint), each with different capability limits, cost models, and
  failure modes.
- "Fast" vs "Pro" vs "dev" vs "distilled" is a real routing decision, not
  a knob — they differ in fidelity, latency, and which features
  (audio-to-video, retake, extend, reframe) are even available.

## Core workflow

```
Idea
  → interview or direct brief
  → choose version: 2.3 / 2.5
  → choose surface: API / ComfyUI / local checkpoint
  → choose tier: fast / pro / dev / distilled
  → choose mode: T2V / I2V / audio-to-video / retake / extend / reframe
  → build the audio-visual event timeline
  → compile prompt + generation settings
  → generate
  → review the take
  → keep / retake one variable / extend / revise
  → update continuity state
```

The central artifact that makes joint audio-video generation controllable
is the **audio-visual event timeline** — see
[`references/audio-video-sync.md`](references/audio-video-sync.md):

| Time | Visual event | Camera | Dialogue | Sound |
|---|---|---|---|---|
| 0–2s | Woman enters frame | Locked medium shot | — | Door latch, room tone |
| 2–5s | She sees the letter | Slow push-in | "You came back." | Paper movement |
| 5–8s | Hand lowers | Camera settles | — | Room becomes quiet |

## Skill map

| Situation | Load | Output |
|---|---|---|
| Vague idea | `ltx-interview` | Focused brief + next path |
| Known scene, single clip | `ltx-prompt` | Production-ready LTX prompt + timeline |
| Long story, multiple clips | `ltx-sequence` | Story spine, continuity ledger, Clip 01 |
| Continue from generated footage | `ltx-continuation` | Next clip from observed end-state |
| Dialogue / music / Foley | `ltx-audio-video` | Synced audio-visual event timeline |
| Camera language | `ltx-camera` | Shot, move, and lens vocabulary |
| Movement and performance | `ltx-motion` | Blocking and physical-performance direction |
| Recurring character/identity | `ltx-characters` | Identity lock across clips |
| Reference images/video/audio | `ltx-reference-workflow` | Role + authority assignment per asset |
| Bad or partial take | `ltx-retake` | One-variable retake plan |
| Hosted API generation | `ltx-api` | Compiled API request (T2V/I2V/A2V/retake/extend/reframe) |
| Local via ComfyUI | `ltx-comfyui` | Validated workflow JSON + node/model check |
| Local/self-hosted inference | `ltx-local` | Checkpoint, VRAM, and sampler selection |
| Output doesn't match intent | `ltx-troubleshoot` | Root-cause diagnosis + repaired prompt |
| Celebrity / brand / IP risk | `ltx-safety` | Production-safe rewrite preserving intent |

## Repository layout

```
ltx-skill/
├── SKILL.md                    # root router
├── agents/                     # agent-runtime manifests
├── skills/                     # 15 skill modules (SKILL.md each)
├── references/                 # filmmaking + platform reference docs
├── schemas/                    # JSON Schemas for structured state
├── scripts/                    # validators, linter, API compiler
├── tests/                      # pytest suite for scripts/ and schemas/
├── evals/                      # eval fixtures + ledger
├── docs/                       # quickstarts
└── .github/workflows/          # CI
```

## Install

```bash
git clone git@github.com:artakharutyunyan/ltx-skill.git
cd ltx-skill

# Claude Code (personal)
python3 scripts/install_skill.py --dest ~/.claude/skills

# Custom destination
python3 scripts/install_skill.py --dest /path/to/.claude/skills
```

The installer stages files atomically and fails closed on incomplete
copies. It does not install `tests/`, `evals/`, or `.github/`.

## Validate (offline, no API keys, no network)

```bash
python3 scripts/validate_repo.py
pytest tests/
```

`scripts/compile_api_request.py` and `scripts/validate_comfy_workflow.py`
are dry-run by default — they build and validate a request/workflow
without calling any network endpoint. Live API calls require an explicit
`--live` flag; see [SECURITY.md](SECURITY.md).

## Requirements

- Python **3.9+** (CI tests 3.9–3.12).
- `pip install -r scripts/requirements.txt` for schema validation
  (`jsonschema`) and tests (`pytest`) — the scripts run without it, but
  `validate_repo.py` will only JSON-parse schemas instead of fully
  validating them, and warn accordingly.

## Scope note

This package deliberately covers **fewer skills, less platform breadth,
and less defensive infrastructure** than it could. Runtime skill content
(`skills/`, `references/`, `schemas/`) is kept separate from maintainer
tooling (`scripts/`, `tests/`, `evals/`) so the portable package stays
small. Platform facts (pricing, resolutions, checkpoint names) live in one
source-dated file rather than scattered across skills, because those facts
go stale — verify live before relying on them for anything billed.

## License

MIT — see [LICENSE](LICENSE).
