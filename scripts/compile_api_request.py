#!/usr/bin/env python3
"""Compiles a hosted-API generation request and validates it against
schemas/generation-request.schema.json. Dry-run by default — builds and
prints the request without making any network call.

Live calls require BOTH an explicit --live flag AND both LTX_API_KEY and
LTX_API_BASE_URL set in the environment. This script does not hardcode a
guessed API hostname; you must supply the base URL yourself from the
current official docs (see references/api-status.md). See SECURITY.md
for why this is deliberately not a bare default.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO_ROOT / "schemas" / "generation-request.schema.json"

MODE_ENDPOINTS = {
    "t2v": "v2/text-to-video",
    "i2v": "v2/image-to-video",
    "a2v": "v2/audio-to-video",
    "retake": "v2/retake",
    "extend": "v2/extend",
    "reframe": "v2/reframe",
    "hdr_upscale": "v2/hdr-upscale",
}


def build_request(args: argparse.Namespace) -> dict:
    request: dict = {
        "model": args.model,
        "mode": args.mode,
        "prompt": args.prompt,
        "async": not args.sync,
        "live": args.live,
    }
    if args.resolution:
        request["resolution"] = args.resolution
    if args.auto_duration:
        request["autoDuration"] = True
    elif args.duration is not None:
        request["durationSeconds"] = args.duration
    if args.reference:
        request["referenceAssets"] = args.reference
    if args.source_job_id:
        request["sourceJobId"] = args.source_job_id
    return request


def validate(request: dict) -> list[str]:
    try:
        import jsonschema
    except ImportError:
        return [
            "jsonschema not installed — run `pip install -r "
            "scripts/requirements.txt` to validate; skipping validation."
        ]

    schema = json.loads(SCHEMA_PATH.read_text())
    validator = jsonschema.Draft202012Validator(schema)
    return [
        f"{'/'.join(str(p) for p in e.path) or '<root>'}: {e.message}"
        for e in sorted(validator.iter_errors(request), key=str)
    ]


def send_live(request: dict) -> dict:
    api_key = os.environ.get("LTX_API_KEY")
    base_url = os.environ.get("LTX_API_BASE_URL")
    if not api_key or not base_url:
        raise SystemExit(
            "Live call requested but LTX_API_KEY and/or LTX_API_BASE_URL "
            "is not set. This script will not guess an API hostname — set "
            "LTX_API_BASE_URL to the current official base URL from "
            "docs.ltx.io, and LTX_API_KEY to your key, then retry."
        )
    endpoint = MODE_ENDPOINTS[request["mode"]]
    url = f"{base_url.rstrip('/')}/{endpoint}"
    body = json.dumps(request).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True,
                         choices=["ltx-2-3-fast", "ltx-2-3-pro", "ltx-2-5-fast", "ltx-2-5-pro"])
    parser.add_argument("--mode", required=True, choices=list(MODE_ENDPOINTS))
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--resolution", choices=["720p", "1080p", "1440p", "4k"])
    parser.add_argument("--duration", type=float, help="Duration in seconds (0-20).")
    parser.add_argument("--auto-duration", action="store_true",
                         help="LTX-2.5 only — let the model predict duration.")
    parser.add_argument("--reference", action="append", default=[],
                         help="Reference asset id/path; repeatable.")
    parser.add_argument("--source-job-id",
                         help="Required for retake/extend/reframe/hdr_upscale.")
    parser.add_argument("--sync", action="store_true", help="Use v1 sync endpoint instead of v2 async.")
    parser.add_argument("--live", action="store_true",
                         help="Actually send the request. Requires LTX_API_KEY and LTX_API_BASE_URL.")
    args = parser.parse_args(argv)

    if args.mode in {"retake", "extend", "reframe", "hdr_upscale"} and not args.source_job_id:
        parser.error(f"--mode {args.mode} requires --source-job-id")

    request = build_request(args)
    errors = validate(request)

    print(json.dumps(request, indent=2))
    if errors:
        print("\nSchema validation errors:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        if any("not installed" not in e for e in errors):
            return 1

    if args.live:
        print("\n--live set: sending request...", file=sys.stderr)
        result = send_live(request)
        print(json.dumps(result, indent=2))
    else:
        print("\n(dry run — pass --live with LTX_API_KEY and LTX_API_BASE_URL set to send)", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
