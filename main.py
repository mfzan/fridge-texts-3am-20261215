#!/usr/bin/env python3
"""Write the fridge's 3 a.m. text to /output/entry.txt.

The joke is a fridge doing what fridges cannot: keeping receipts.
It watched the "saved for tomorrow" chicken disappear, identified
the culprit, and texted a dry little incident report while he is
still standing in its light, chewing.
"""

import os

TIMESTAMP = "3:04am update: "
INCIDENT = "the 'saved for tomorrow' chicken is gone. "
VERDICT = "culprit identified: you, still standing in my light, chewing."
TEXT = TIMESTAMP + INCIDENT + VERDICT

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 160


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    text.encode("utf-8")


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    validate(TEXT)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
