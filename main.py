#!/usr/bin/env python3
"""One line only: the cat's honest review of its human.

The review is kept as the cat's own scorecard — one verdict per clause —
and the single printed line is assembled from it, so the output stays
exactly the one line the bounty asks for.
"""

import sys

VERDICTS = (
    "Three stars:",
    "the food is punctual,",
    "the lap is warm,",
    "but he closes doors on the cat who pays the rent in hair.",
)


def review():
    """Return the cat's honest review as one line."""
    return " ".join(VERDICTS)


def main(argv=None):
    sys.stdout.write(review() + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
