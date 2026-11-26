#!/usr/bin/env python3
"""The Dog Ate My Homework: Funniest Excuse — make.fun entry.

The dog speaks for itself, in its own voice, after being caught eating
the homework. The twist: the excuse is a FOOD REVIEW. The homework was
the best thing the human ever wrote, so the dog ate all of it — and
treats that as the highest praise, not a crime. No remorse, no
embarrassment: the dog believes it did nothing wrong. In fact it did
the human a favour, and it expects thanks.

The program writes exactly one line to /output/entry.txt.
"""

import os
import stat

ENTRY = (
    "Five stars. Best thing you've ever written \u2014 warm, tender, "
    "fresh off the printer. I ate every page. You're welcome."
)


def main() -> None:
    os.umask(0o022)
    # The gate only accepts 1-200 characters: fail loudly here rather
    # than shipping an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(
            "entry must be 1-200 characters, got %d" % len(ENTRY)
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    existed = os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if not existed:
        # A directory this program created itself (never the
        # grader-provided /output, which already exists) gets 0755.
        os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user, so every file we
    # create under /output must be world-readable (0644). Never chmod
    # the grader-provided /output directory itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
