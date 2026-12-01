"""Cat Hotel Review: One Line, No Mercy.

Writes one line, in a cat's voice, reviewing its human the way a guest
would review a hotel stay, to /output/entry.txt.
"""

import os

REVIEW = (
    "Housekeeping empties my spa daily, serves the same grey pellets "
    "forever, and folds my warm laundry bed — one star; I stay only "
    "because checkout needs thumbs."
)


def check_gate(text):
    """The sealed scorer takes UTF-8 text of 1 to 159 characters."""
    if not 1 <= len(text) <= 159:
        raise ValueError("review must be 1 to 159 characters")
    if not text.strip():
        raise ValueError("review must not be only white space")
    if "\n" in text:
        raise ValueError("review must be one line")


def main():
    check_gate(REVIEW)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
