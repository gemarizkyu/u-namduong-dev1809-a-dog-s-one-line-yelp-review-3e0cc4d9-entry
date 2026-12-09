"""A Dog's One-Line Yelp Review entry.

Writes a single original one-line Yelp review, written by a dog about
the vet, to /output/entry.txt.

Deterministic: no clock, no randomness, no network, no model calls.
The review is 147 characters, one line, inside the 1-200 gate.
"""

import os
from pathlib import Path

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 The vet smelled of cold metal and fear, "
    "poked my butt, then bribed me with a biscuit. "
    "One star \u2014 but I would do it all again for the biscuit."
)


def build_review() -> str:
    """Return the single review line.

    Dog logic drives the verdict: the vet is judged by smell (cold
    metal and fear) and by snack (the biscuit bribe), not by any human
    priority. The star rating is part of the joke -- one star, yet the
    punchline re-reads the whole review: the dog would go through it
    all again for the biscuit.
    """
    return REVIEW


def main() -> None:
    """Write the review to $MAKEFUN_OUTPUT_DIR/entry.txt.

    No trailing newline: the file holds the line alone, 147 characters
    of UTF-8, so the sealed scorer counts the review itself and
    nothing else.
    """
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output = output_dir / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_review(), encoding="utf-8")


if __name__ == "__main__":
    main()
