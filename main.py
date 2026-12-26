# SPDX-License-Identifier: MIT
"""Hamster vs. Croissant: The Wordless Rescue.

Copies the bundled wordless illustration to the output directory as
entry.png. The picture shows a tiny hamster in a red ribbon harness
hauling a giant bakery croissant across a butter-slick kitchen
counter, cheeks puffed, feet slipping, sweat flying: the whole joke
with no words at all.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "picture.png"


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return HERE


MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def main() -> None:
    os.umask(0o022)
    if SOURCE.stat().st_size > MAX_BYTES:
        raise SystemExit("picture.png exceeds the 1 MiB gate")
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    os.chmod(dest, 0o644)


if __name__ == "__main__":
    main()
