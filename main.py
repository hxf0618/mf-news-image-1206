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
    shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))


if __name__ == "__main__":
    main()
