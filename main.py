#!/usr/bin/env python3
"""Entrypoint for 'The World in One Page — Monday 7 December 2026'.

The front page is pre-rendered as entry.png (drawn from scratch by
draw_frontpage.py with Pillow). This entrypoint copies that exact file
into the output directory so the submitted image is byte-identical on
every run: no re-rendering, no randomness, no time-dependent output.

Output directory resolution:
  1. $MAKEFUN_OUTPUT_DIR when set
  2. /output when it exists or can be created
  3. ./output
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") or _can_create("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def _can_create(path):
    try:
        os.makedirs(path, exist_ok=True)
        return True
    except OSError:
        return False


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print("wrote", dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
