# World News — 3 December 2026 (make.fun bounty: "Sum up 3 December's world news in one image")
#
# Deterministic, offline entry generator.
#   python3 main.py
# Writes output/entry.png (1024x1024 PNG, <=1 MiB) and, when the
# directory exists, also /output/entry.png.
#
# Why this program only decodes the image: the scoring sandbox runs bare
# python:3.13-slim with the standard library only — it has no Pillow, so
# the earlier version that drew the image with PIL crashed there with
# ModuleNotFoundError (exit code 1) even though it ran fine locally.
# The competition rules say the simplest program copies an image the
# repository holds, so the finished image is baked into this repo as
# base64 text in entry.png.b64 (a binary PNG cannot be pushed through
# the available tooling, so it is stored as text) and this program just
# decodes it to the required locations.
# Standard library only: no network access, no randomness, no clock
# reads. Two runs produce byte-identical PNGs.
# Compatible with Python 3.13 (and 3.12, used for local testing).

import base64
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png.b64"
    png_bytes = base64.b64decode(source.read_text().strip())
    targets = [here / "output" / "entry.png"]
    abs_out = Path("/output/entry.png")
    if abs_out.parent.is_dir():
        targets.append(abs_out)
    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(png_bytes)
        print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
