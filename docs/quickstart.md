# Quickstart

## 1. Install

```bash
python3 scripts/install_skill.py --dest ~/.claude/skills
```

## 2. Start from a vague idea

Load `skills/ltx-interview/SKILL.md`. It asks a small number of targeted
questions (subject, setting, one visible beat, sound intent) and routes you
to either `ltx-prompt` (single clip) or `ltx-sequence` (multi-clip story).

## 3. Start from a known scene

Load `skills/ltx-prompt/SKILL.md` directly. It walks
[`references/directors-read.md`](../references/directors-read.md) — ten
questions that turn a vague scene into a directable one — then compiles a
prompt plus an audio-visual event timeline
(see [`references/audio-video-sync.md`](../references/audio-video-sync.md)).

## 4. Pick a surface

- Hosted API → `skills/ltx-api/SKILL.md`
- Local via ComfyUI → `skills/ltx-comfyui/SKILL.md`
- Local/self-hosted checkpoint → `skills/ltx-local/SKILL.md`

Each surface skill reads
[`references/model-surface-matrix.md`](../references/model-surface-matrix.md)
for current capability limits before compiling anything — those facts are
dated and must be re-verified for anything billed.

## 5. Review and iterate

A generated take goes back through `skills/ltx-retake/SKILL.md` for a
one-variable retake, or `skills/ltx-troubleshoot/SKILL.md` if the failure
mode isn't obvious. Multi-clip projects update
`schemas/project-state.schema.json`-shaped state after every accepted take.
