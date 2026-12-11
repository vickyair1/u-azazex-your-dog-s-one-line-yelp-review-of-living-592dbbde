"""Write this dog's one-line Yelp review of living with its human.

The review is one line seen from the floor up: two beds were bought,
the feet get slept on anyway, diagonally now, because feet can't
sneak out. The program writes it verbatim, so every run produces
byte-identical output.
"""

import os

REVIEW = (
    "★★★★☆ He bought me a bed. I sleep on his feet. "
    "He bought a bigger bed. Same feet, diagonally now. "
    "Feet can't sneak out. The beds are fine. "
    "The feet are the point."
)


def main() -> None:
    # The gate admits 1-199 characters of UTF-8, not only whitespace.
    assert 1 <= len(REVIEW) <= 199 and REVIEW.strip()
    # Write via a sibling temp file so entry.txt is never half-written.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
