#!/usr/bin/env python3
"""Installs this skill package into a destination skills directory
(e.g. ~/.claude/skills). Copies to a temp staging directory, then does a
single atomic move into place — on failure, the destination is untouched.

Excludes tests/, evals/, and .github/ from the installed copy (maintainer
tooling, not runtime skill content — see README.md's scope note).
"""
from __future__ import annotations

import argparse
import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_NAME = "ltx-skill"
DEFAULT_DEST = Path.home() / ".claude" / "skills"

EXCLUDE_DIRS = {"tests", "evals", ".github", ".git", "scratchpad"}
EXCLUDE_FILES = {".gitignore"}


def _should_copy(path: Path, root: Path) -> bool:
    rel = path.relative_to(root)
    if rel.parts and rel.parts[0] in EXCLUDE_DIRS:
        return False
    if path.name in EXCLUDE_FILES:
        return False
    return True


def stage_copy(root: Path, stage_dir: Path) -> None:
    def ignore(dir_path: str, names: list[str]) -> set[str]:
        dir_p = Path(dir_path)
        skip = set()
        for name in names:
            full = dir_p / name
            if not _should_copy(full, root):
                skip.add(name)
        return skip

    shutil.copytree(root, stage_dir, ignore=ignore, dirs_exist_ok=True)


def install(dest_root: Path) -> Path:
    if not (REPO_ROOT / "SKILL.md").exists():
        raise SystemExit(
            f"refusing to install: {REPO_ROOT} does not look like the "
            f"ltx-skill repo root (no SKILL.md found)"
        )

    final_dest = dest_root / SKILL_NAME
    dest_root.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix=f".{SKILL_NAME}.stage.", dir=dest_root) as tmp:
        stage_dir = Path(tmp) / SKILL_NAME
        stage_copy(REPO_ROOT, stage_dir)

        if not (stage_dir / "SKILL.md").exists():
            raise SystemExit("staging failed: SKILL.md missing from staged copy, aborting")

        backup = None
        if final_dest.exists():
            backup = final_dest.with_name(final_dest.name + ".install-backup")
            if backup.exists():
                shutil.rmtree(backup)
            final_dest.rename(backup)

        try:
            stage_dir.rename(final_dest)
        except OSError:
            # Cross-device or other rename failure — fall back to copy,
            # restore backup on any failure.
            try:
                shutil.copytree(stage_dir, final_dest)
            except Exception:
                if backup is not None:
                    if final_dest.exists():
                        shutil.rmtree(final_dest)
                    backup.rename(final_dest)
                raise

        if backup is not None and backup.exists():
            shutil.rmtree(backup)

    return final_dest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=DEFAULT_DEST,
                         help=f"Destination skills directory (default: {DEFAULT_DEST})")
    args = parser.parse_args(argv)

    try:
        final = install(args.dest.expanduser().resolve())
    except SystemExit:
        raise
    except Exception as e:
        print(f"ERROR: install failed: {e}", file=sys.stderr)
        return 1

    print(f"Installed to {final}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
