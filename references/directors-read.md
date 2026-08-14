# The Director's Read

Ten questions to answer — silently or explicitly — before writing any
narrative LTX prompt. Skipping this and going straight to adjectives
("cinematic," "epic," "emotional") produces generic output because the
model has nothing specific to execute.

Functional/product prompts (turntable shots, UI demos, texture tests) skip
this file entirely and use
[`prompt-grammar.md`](prompt-grammar.md) instead — do not invent dramatic
content to fill these ten slots for a non-narrative request.

## The ten elements

1. **Function** — what is this shot *for* in the larger piece (opener,
   turn, button, transition)? A shot with no function gets padded with
   generic beauty.
2. **Turn** — what changes between the first frame and the last? If
   nothing changes, it's a photo, not a shot.
3. **POV** — whose experience is the camera aligned with? Even a locked
   wide shot has an implied observer.
4. **Power shift** — who has leverage at the start, and does that change?
   Silence on this defaults to nothing happening.
5. **Objective** — what does the subject want in this moment, specifically
   (not "to feel sad" — an *action* they're pursuing)?
6. **Obstacle / tactic** — what's in the way, and what do they do about it
   within the shot?
7. **Contradiction** — where does behavior not match the "obvious" emotion?
   (Someone hiding relief as grief; someone calm doing something violent.)
   This is what makes a beat read as directed rather than illustrated.
8. **Visible suppressed behavior** — what does the subject almost do and
   stop? A hand that almost reaches, then doesn't.
9. **Non-transferable detail** — one concrete, specific detail that
   couldn't be swapped into a different scene without rewriting it (a
   specific object, a specific line, a specific gesture).
10. **Genre refusal** — explicitly state what this is *not* ("not a
    horror beat," "not comedic") when the setup could plausibly be
    misread. LTX has no other signal for tone besides what you write.

## Worked example

**Generic (do not do this):**
> epic cinematic shot of a woman reading a letter, emotional, beautiful
> lighting

**Directed:**
> A woman at a kitchen table reads the letter twice. Her hands lower and
> go still — she was braced to be angry and isn't. Camera: medium
> close-up at eye level, slow push-in that settles when her hands stop.
> Soft window light keeps her face plain, not glamorous. Not a
> melodrama beat — she stays quiet.
>
> Sound: room tone, one chair scrape at the start, near-silence under
> the stillness. No score.

Ten elements present: function (emotional turn, mid-scene), turn
(braced-for-anger → stillness), POV (aligned with her, not an outside
observer), power shift (the letter had power over her; by the end she's
absorbed it), objective (find out what's in the letter), obstacle/tactic
(reads it twice to be sure), contradiction (braced for anger, gets calm),
visible suppressed behavior (hands almost react, then don't), 
non-transferable detail (the chair scrape, the specific "twice"), genre
refusal ("not a melodrama beat").

## When to compress

Not every clip needs all ten spelled out in the final prompt text — some
are implicit once the others are clear. But all ten should be *decided*
before writing, even if two or three stay implicit in the prose. Silently
skipping the decision (not just the prose) is what produces invented,
generic drama.
