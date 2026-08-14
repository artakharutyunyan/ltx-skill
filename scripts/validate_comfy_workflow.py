#!/usr/bin/env python3
"""Validates a ComfyUI workflow JSON (API/prompt export format: a dict of
node_id -> {class_type, inputs}) for internal consistency, per
references/comfyui-workflows.md. Offline — does not check that files
referenced by the workflow actually exist on disk, and does not talk to a
running ComfyUI instance.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Node names known (at time of writing) to belong to the 2.3-era package,
# per references/comfyui-workflows.md. Not exhaustive.
KNOWN_23_NODES = {
    "LTXVAudioOnlyModel",
    "LTXVAudioOnlyEmptyVideoLatent",
    "LTXVConcatAVLatent",
    "LTXVAudioVAEDecode",
    "LTXVHDRDecodePostprocess",
}

REQUIRED_NODES_BY_TYPE = {
    "audio_only": {"LTXVAudioOnlyModel", "LTXVAudioOnlyEmptyVideoLatent"},
}

# Filename fragments expected for each version's model layout, per
# references/local-hardware-profiles.md / comfyui-workflows.md.
VERSION_FILENAME_MARKERS = {
    "2.3": ["2.3-22b", "gemma-3", "taeltx2_3"],
    "2.5": ["2.5-22b", "gemma4", "ltx-2.5"],
}


def _iter_string_values(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _iter_string_values(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from _iter_string_values(v)


def validate_workflow(workflow: dict, *, version: str | None, workflow_type: str | None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    if not isinstance(workflow, dict) or not workflow:
        errors.append("workflow JSON must be a non-empty object of node_id -> node")
        return errors, warnings

    node_ids = set(workflow.keys())
    class_types = set()

    for node_id, node in workflow.items():
        if not isinstance(node, dict):
            errors.append(f"node {node_id}: expected an object")
            continue
        class_type = node.get("class_type")
        if not class_type:
            errors.append(f"node {node_id}: missing class_type")
        else:
            class_types.add(class_type)

        inputs = node.get("inputs", {})
        if not isinstance(inputs, dict):
            errors.append(f"node {node_id}: inputs must be an object")
            continue

        for input_name, value in inputs.items():
            # ComfyUI link references are [upstream_node_id, output_index]
            if isinstance(value, list) and len(value) == 2 and isinstance(value[0], str):
                upstream_id = value[0]
                if upstream_id not in node_ids:
                    errors.append(
                        f"node {node_id} input '{input_name}': references "
                        f"missing upstream node '{upstream_id}'"
                    )

    if workflow_type:
        required = REQUIRED_NODES_BY_TYPE.get(workflow_type)
        if required is None:
            warnings.append(
                f"no known required-node set for workflow_type='{workflow_type}' "
                f"— add it to REQUIRED_NODES_BY_TYPE if this becomes common"
            )
        else:
            missing = required - class_types
            if missing:
                errors.append(
                    f"workflow_type='{workflow_type}' is missing required "
                    f"node(s): {', '.join(sorted(missing))}"
                )

    if version:
        other_version = "2.5" if version == "2.3" else "2.3"
        all_strings = " ".join(_iter_string_values(workflow)).lower()
        other_markers_present = [
            m for m in VERSION_FILENAME_MARKERS[other_version] if m.lower() in all_strings
        ]
        if other_markers_present:
            errors.append(
                f"workflow declared as version={version} but references "
                f"{other_version}-line file marker(s): "
                f"{', '.join(other_markers_present)} — 2.3 and 2.5 use "
                f"different single-file/component-based layouts, see "
                f"references/comfyui-workflows.md"
            )

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workflow", type=Path, help="Path to a workflow JSON file.")
    parser.add_argument("--version", choices=["2.3", "2.5"], help="Expected LTX version.")
    parser.add_argument("--workflow-type", choices=sorted(REQUIRED_NODES_BY_TYPE), default=None)
    args = parser.parse_args(argv)

    try:
        workflow = json.loads(args.workflow.read_text())
    except (OSError, json.JSONDecodeError) as e:
        print(f"ERROR: could not read/parse {args.workflow}: {e}", file=sys.stderr)
        return 2

    errors, warnings = validate_workflow(workflow, version=args.version, workflow_type=args.workflow_type)

    for w in warnings:
        print(f"WARN:  {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if not errors and not warnings:
        print("OK: no issues found")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
