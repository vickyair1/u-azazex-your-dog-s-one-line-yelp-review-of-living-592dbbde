"""Write this dog's one-line Yelp review of living with its human.

The review is one line seen from the floor up: the table gets an
apology, the paw gets nothing, and rent under that table is one
dropped chip most Fridays. The program writes it verbatim, so every
run produces byte-identical output.
"""

import os

REVIEW = (
    "★★★★☆ He says sorry to the table when he bumps it. "
    "My paw, stepped on twice this week, gets nothing. "
    "I live under that table now. "
    "Rent is one dropped chip, most Fridays. Fair."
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
