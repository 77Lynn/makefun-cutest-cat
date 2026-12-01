#!/usr/bin/env python3
"""make.fun entry: Cutest Cat Picture Showdown.

Copies the bundled entry.png (a silver tabby kitten in a flower garden
with a butterfly on its nose) to the harness output location.
Deterministic, stdlib only, no network.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_path() -> Path:
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.png"
    system_out = Path("/output")
    if system_out.is_dir():
        return system_out / "entry.png"
    return HERE / "output" / "entry.png"


MAX_ENTRY_BYTES = 1_048_576  # the bounty's gate caps entry.png at 1 MiB


def check_source() -> None:
    """Fail loudly if the bundled image is missing or over the gate cap."""
    if not SOURCE.is_file():
        raise SystemExit(f"entry image is missing: {SOURCE}")
    size = SOURCE.stat().st_size
    if size > MAX_ENTRY_BYTES:
        raise SystemExit(
            f"entry image is {size} bytes, over the {MAX_ENTRY_BYTES}-byte cap"
        )


def main() -> int:
    check_source()
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
