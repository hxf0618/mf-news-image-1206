"""Entry program for the make.fun news-image bounty of 6 December 2026.

The image (entry.png, shipped in this repository) sums up the world news
of Sunday 6 December 2026 in six panels. This program only copies it to
the output path the grader reads. Standard library only, no network,
and byte-for-byte deterministic across runs.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    # Guard: refuse to ship anything that is not the verified 1024x1024
    # PNG under 1 MiB, so a bad rebuild can never silently replace the entry.
    with open(SRC, "rb") as f:
        head = f.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}, want 1024x1024"
    assert os.path.getsize(SRC) < 1_048_576, "entry.png is over 1 MiB"
    shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))


if __name__ == "__main__":
    main()
