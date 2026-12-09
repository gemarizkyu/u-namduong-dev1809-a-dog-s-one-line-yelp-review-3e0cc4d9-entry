"""A Dog's One-Line Yelp Review entry.

Writes a single original one-line Yelp review, written by a dog about
the vet, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic: no clock, no randomness, no network, no model calls.
The review is 147 characters, one line, inside the 1-200 gate.
"""

import os
from pathlib import Path

# --- Named parts of the review line -------------------------------------
# The line is assembled from four named parts instead of one literal so
# the joke's structure stays readable: a star rating, the setup (what
# the vet did), the detail (the bribe), and the punchline (the verdict
# the dog immediately undercuts). Joining them with single spaces is
# the only formatting; the sealed scorer sees exactly one line.

RATING = "\u2605\u2606\u2606\u2606\u2606"  # one star out of five

SETUP = "The vet smelled of cold metal and fear, poked my butt,"

DETAIL = "then bribed me with a biscuit."

PUNCH = "One star \u2014 but I would do it all again for the biscuit."

# The parts, in reading order. The em dash in the punchline turns the
# one-star verdict into a joke: the dog complains, then admits he
# would repeat the whole visit for the biscuit.
PARTS = (RATING, SETUP, DETAIL, PUNCH)


def build_review() -> str:
    """Assemble the single review line from its named parts.

    Dog logic drives the verdict: the vet is judged by smell (cold
    metal and fear) and by snack (the biscuit bribe), not by any human
    priority. The star rating is part of the joke -- one star, yet the
    punchline re-reads the whole review: the dog would go through it
    all again for the biscuit.
    """
    return " ".join(PARTS)


def validate_review(line: str) -> str:
    """Self-check gate: enforce the entry rules before writing.

    The sealed scorer requires a single line of 1-200 characters that
    is not whitespace only and is valid UTF-8. Anything else is a
    bug in the assembly above, so fail loudly instead of writing a
    bad file.
    """
    if not line or not line.strip():
        raise ValueError("review line must not be empty or whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"review must be 1-200 characters, got {len(line)}")
    # Round-trip through UTF-8 to prove the line is encodable as-is.
    line.encode("utf-8")
    return line


def main() -> None:
    """Write the validated review to $MAKEFUN_OUTPUT_DIR/entry.txt.

    No trailing newline: the file holds the line alone, 147 characters
    of UTF-8, so the sealed scorer counts the review itself and
    nothing else.
    """
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output = output_dir / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validate_review(build_review()), encoding="utf-8")


if __name__ == "__main__":
    main()
