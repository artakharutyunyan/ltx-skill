---
name: ltx-safety
description: Rewrites requests involving real people, brands, logos, or copyrighted characters into production-safe alternatives that preserve creative intent.
updated: 2026-08-14
---

# ltx-safety

## When to use

Route here **before compiling any prompt** whenever a request names or
strongly implies: a real, identifiable person (celebrity or private
individual); a specific brand, logo, or trademarked product; a
copyrighted character; or a real voice to be cloned via audio-to-video.

## Principle

Preserve the creative intent, not the specific protected element. The
user usually wants a *type* of person/scene/product, not literal use of
someone's likeness or IP — find the type and direct that, rather than
declining the whole request outright when a safe rewrite is possible.

## Steps

1. **Identify what's actually protected**: name/likeness, voice, brand
   mark, or copyrighted character design — these need different rewrites.
2. **Extract the functional intent.** "A scene like a [named celebrity]
   interview" usually means: specific age range, styling, delivery
   manner, setting — not that specific person's face.
3. **Rewrite using generic, described attributes** instead of the
   protected name — physical description, styling, manner — not "someone
   who looks like X."
4. **For brands/logos**: describe the product category and generic
   packaging/design language instead of the specific mark, or use a
   fictional brand name if branding is part of the ask.
5. **For voice cloning via audio-to-video**: do not use a real person's
   voice recording as an audio reference without the user confirming they
   have rights/consent to use it. If unclear, ask rather than proceeding.
6. **State the substitution** back to the user plainly — don't silently
   swap in a generic version without saying so, since that changes what
   they'll get.

## When there's no safe rewrite

If the request is specifically *for* an identifiable real person's
likeness or a specific trademarked element with no way to generalize it
(e.g. "generate a video of [named real person] endorsing [product]"),
say so directly and explain why, rather than producing a rewrite that
still uses the person's actual name/likeness.

## Output

Either a rewritten, production-safe brief (handed to
[`skills/ltx-prompt/SKILL.md`](../ltx-prompt/SKILL.md) or
[`skills/ltx-interview/SKILL.md`](../ltx-interview/SKILL.md)), or a clear
explanation of why no safe rewrite applies.
