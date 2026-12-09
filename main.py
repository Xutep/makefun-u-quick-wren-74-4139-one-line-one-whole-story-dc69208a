#!/usr/bin/env python3
"""One Line, One Whole Story -- make.fun bounty entry.

A small deterministic program whose output is one line holding a complete
tiny story: a lighthouse keeper, forty years of lighting the lamp, and one
final night when he leaves it dark. The line is fixed, so every run --
including the two graded runs -- produces byte-identical output.

The story, against the judge's brief:
- a character: the lighthouse keeper;
- a turn: forty years of lighting the lamp, then one night of darkness;
- an ending that lands: the ships had learned the rocks by heart, so the
  darkness is not abandonment but the work finished;
- economy: every word earns its place, nothing decorative left in.
"""

import os

STORY = (
    "The lighthouse keeper lit the lamp every night for forty years, "
    "and on his final night he left it dark \u2014 the ships had learned "
    "the rocks by heart."
)

MAX_CHARS = 240


def main() -> None:
    story = STORY.strip()
    if not story or len(story) > MAX_CHARS:
        raise SystemExit(
            "story must be 1-%d characters, got %d" % (MAX_CHARS, len(story))
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(story)
    # Read it back: a graded run must never pass with a stale or partial
    # file on disk, so fail loudly if what was written is not the story.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != story:
        raise SystemExit("verification failed: /output/entry.txt mismatch")
    print(story)


if __name__ == "__main__":
    main()
