#!/usr/bin/env python3
"""One-line Yelp review of living with my human, written by the dog.

The program validates the review (single line, at most 199 characters,
opening with a 1-5 star rating), writes it to the output directory, and
prints it.
"""

import os
import re
import sys
from pathlib import Path

REVIEW = (
    "3 stars: the Wi-Fi password is my name, 'walkies' starts 40 minutes "
    "late, and the vacuum has attacked 214 times; still, he saves me the "
    "last bite and sleeps diagonally so I get the pillow."
)

MAX_LENGTH = 199
RATING_RE = re.compile(r"^([1-5]) stars?\b")


def validate(line: str) -> int:
    """Return the star rating, raising ValueError on any rule breach."""
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    if not line.strip():
        raise ValueError("review must not be empty")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"review is {len(line)} characters; limit is {MAX_LENGTH}"
        )
    match = RATING_RE.match(line)
    if not match:
        raise ValueError("review must open with a 1-5 star rating")
    return int(match.group(1))


def cross_check_entry_file() -> None:
    """The committed entry.txt, when present, must match REVIEW exactly."""
    committed = Path(__file__).resolve().parent / "entry.txt"
    if not committed.is_file():
        return
    on_disk = committed.read_text(encoding="utf-8").strip()
    if on_disk != REVIEW:
        raise ValueError("entry.txt does not match the review in main.py")


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> int:
    rating = validate(REVIEW)
    assert 1 <= rating <= 5
    cross_check_entry_file()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REVIEW + "\n", encoding="utf-8")
    # Round-trip check: what landed on disk is one line and unchanged.
    written = target.read_text(encoding="utf-8")
    if written != REVIEW + "\n" or validate(written.strip()) != rating:
        raise ValueError("written entry.txt failed round-trip validation")
    print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
