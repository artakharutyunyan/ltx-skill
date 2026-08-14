#!/usr/bin/env python3
"""Lints a compiled LTX prompt string against references/prompt-grammar.md
and references/directors-read.md rules. Offline, no network, no deps
beyond the standard library.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field

GENERIC_ADJECTIVES = {
    "cinematic", "epic", "beautiful", "stunning", "breathtaking",
    "award-winning", "hyperrealistic", "photorealistic", "8k", "4k",
    "masterpiece", "high quality", "high-quality", "dramatic", "emotional",
    "amazing", "incredible", "professional", "trending",
}

BEAT_CONJUNCTIONS = re.compile(r"\bthen\b|\bafter that\b|\bnext,\b", re.IGNORECASE)


@dataclass
class LintResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors

    def to_dict(self) -> dict:
        return {"ok": self.ok, "errors": self.errors, "warnings": self.warnings}


def _count_generic_adjectives(prompt: str) -> list[str]:
    lower = prompt.lower()
    found = []
    for word in GENERIC_ADJECTIVES:
        pattern = r"\b" + re.escape(word) + r"\b"
        if re.search(pattern, lower):
            found.append(word)
    return found


def lint_prompt(prompt: str, *, has_sound_field: bool | None = None) -> LintResult:
    """Lint a single compiled prompt string.

    `has_sound_field` lets a caller assert whether a sound/dialogue clause
    is present out-of-band (e.g. from a PromptSpec's timeline); if None,
    this function does a best-effort text heuristic instead.
    """
    result = LintResult()

    if not prompt or not prompt.strip():
        result.errors.append("prompt is empty")
        return result

    adjectives = _count_generic_adjectives(prompt)
    if len(adjectives) >= 3:
        result.errors.append(
            f"adjective-stacking: {len(adjectives)} generic adjectives found "
            f"({', '.join(sorted(adjectives))}) — replace with concrete camera/"
            f"light/action detail per references/prompt-grammar.md"
        )
    elif adjectives:
        result.warnings.append(
            f"generic adjective(s) present: {', '.join(sorted(adjectives))} — "
            f"consider a concrete instruction instead"
        )

    if has_sound_field is None:
        sound_keywords = ("sound:", "dialogue:", "silence", "room tone", "no dialogue", "no music")
        if not any(k in prompt.lower() for k in sound_keywords):
            result.warnings.append(
                "no explicit sound/dialogue field detected — LTX generates "
                "audio jointly; state dialogue, ambience, or explicit "
                "near-silence per references/audio-video-sync.md"
            )
    elif has_sound_field is False:
        result.errors.append(
            "sound field explicitly absent — every prompt must state "
            "dialogue, ambience-only, or explicit near-silence"
        )

    beat_markers = len(BEAT_CONJUNCTIONS.findall(prompt))
    if beat_markers >= 2:
        result.warnings.append(
            f"{beat_markers} sequential-beat markers ('then'/'after that') "
            f"found — this may be cramming multiple beats into one short "
            f"clip; consider references/prompt-grammar.md's one-beat rule "
            f"and skills/ltx-sequence for multi-beat stories"
        )

    quoted = re.findall(r'"[^"]{1,200}"', prompt)
    unquoted_says = re.search(r"\bsays? something\b", prompt, re.IGNORECASE)
    if unquoted_says:
        result.errors.append(
            "unquoted, paraphrased dialogue detected ('says something...') "
            "— quote the exact line per references/prompt-grammar.md"
        )

    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", nargs="?", help="Prompt text. Reads stdin if omitted.")
    parser.add_argument("--json", action="store_true", help="Emit JSON result instead of text.")
    args = parser.parse_args(argv)

    prompt = args.prompt if args.prompt is not None else sys.stdin.read()
    result = lint_prompt(prompt)

    if args.json:
        print(json.dumps(result.to_dict(), indent=2))
    else:
        for e in result.errors:
            print(f"ERROR: {e}")
        for w in result.warnings:
            print(f"WARN:  {w}")
        if result.ok and not result.warnings:
            print("OK: no issues found")

    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
