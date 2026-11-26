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
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user, so every file we
    # create under /output must be world-readable (0644). Never chmod
    # the grader-provided /output directory itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
