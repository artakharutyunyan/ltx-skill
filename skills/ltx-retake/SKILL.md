---
name: ltx-retake
description: Plans a contained, one-variable retake for a take that's close but flawed.
updated: 2026-08-14
---

# ltx-retake

## When to use

The take is recognizably close to the brief but has one identifiable
flaw (wrong camera timing, a Foley cue in the wrong place, an off
expression). If the failure mode is unclear or the take is far off-brief,
use [`skills/ltx-troubleshoot/SKILL.md`](../ltx-troubleshoot/SKILL.md)
instead — retake assumes you already know what's wrong.

## The one-variable rule

**Change exactly one thing between the flawed take and the retake.**
Changing multiple variables at once (camera, sound, and lighting all in
one retake) makes it impossible to tell which change fixed — or broke —
the result, and burns budget re-rolling variables that were already fine.

## Steps

1. **Name the flaw precisely.** Not "it's not quite right" — the specific
   variable (e.g. "the push-in started a beat too early").
2. **Identify which single field to change**: prompt text (camera/light/
   sound/motion clause), reference asset, tier, or seed — pick one.
3. **Leave everything else identical**, including seed if the surface
   supports seed pinning — isolate the change.
4. **Log the retake** in the sequence's rejected-take record (if part of
   a sequence) — reason, what changed, whether it worked — per
   [`sequence-state.md`](../../references/sequence-state.md). This is
   what makes future retakes faster instead of starting from zero each
   time.
5. **Route to the surface skill** (`ltx-api`/`ltx-comfyui`/`ltx-local`)
   using its retake/regenerate mechanism where one exists, rather than
   issuing a fresh T2V/I2V call from scratch — see
   [`api-status.md`](../../references/api-status.md) for the hosted API's
   retake-as-follow-up-request pattern.

## When one-variable isn't converging

If two or three one-variable retakes in a row haven't fixed the flaw, stop
retaking and switch to
[`skills/ltx-troubleshoot/SKILL.md`](../ltx-troubleshoot/SKILL.md) — the
assumed cause was probably wrong.
