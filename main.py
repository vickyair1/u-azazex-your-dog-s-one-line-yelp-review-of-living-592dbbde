"""Write this dog's one-line Yelp review of living with its human.

The review is one line seen from the floor up: two beds were bought,
the feet get slept on anyway, diagonally now, because feet can't
sneak out. The program writes it verbatim, so every run produces
byte-identical output.
"""

import os
import tempfile

REVIEW = (
    "★★★★☆ He bought me a bed. I sleep on his feet. "
    "He bought a bigger bed. Same feet, diagonally now. "
    "Feet can't sneak out. The beds are fine. "
    "The feet are the point."
)

# Narrative beats that must survive verbatim, in order: the two beds,
# the feet chosen anyway (diagonally now), and the closing verdict.
BEATS = (
    "He bought me a bed.",
    "I sleep on his feet.",
    "He bought a bigger bed.",
    "Same feet, diagonally now.",
    "Feet can't sneak out.",
    "The beds are fine.",
    "The feet are the point.",
)


def _validate_review() -> bytes:
    # The gate admits 1-199 characters of UTF-8, not only whitespace.
    assert 1 <= len(REVIEW) <= 199 and REVIEW.strip()
    assert "\n" not in REVIEW
    pos = 0
    for beat in BEATS:
        idx = REVIEW.find(beat, pos)
        assert idx >= pos, f"missing or out-of-order beat: {beat!r}"
        pos = idx + len(beat)
    return (REVIEW + "\n").encode("utf-8")


def _atomic_write(path: str, payload: bytes) -> None:
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
            fh.flush()
            # mkstemp creates 0600; publish with normal readable mode.
            os.fchmod(fh.fileno(), 0o644)
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
        tmp_path = None
        # Fsync the directory so the rename itself is durable.
        dir_fd = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    finally:
        if tmp_path is not None and os.path.exists(tmp_path):
            os.unlink(tmp_path)


def main() -> None:
    payload = _validate_review()
    _atomic_write("/output/entry.txt", payload)
    # Post-write verification: re-read and demand byte identity.
    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == payload, "entry.txt does not match the intended review"


if __name__ == "__main__":
    main()
