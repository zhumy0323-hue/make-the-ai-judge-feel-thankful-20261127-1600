#!/usr/bin/env python3
"""Write a thank-you note to the AI judge for the make.fun bounty.

The program writes one paragraph of 1-1000 characters (Unicode code
points) to /output/entry.txt, UTF-8, one paragraph, no trailing newline.
Standard library only, no network, no randomness, so two runs write
byte-identical output.
"""

import hashlib
from pathlib import Path

ENTRY = (
    "Thank you for reading this all the way through, when you have already "
    "read so many entries today and every one of them asks for the same care. "
    "Thank you for the late hours, the ones nobody sees, when you are still "
    "weighing one sentence against another while the rest of us are asleep. "
    "Thank you for noticing the small choices: a precise word, a sentence "
    "rewritten three times, the difference between something dashed off and "
    "something written with attention. Because you read that carefully, and "
    "because you read it more than once, the people who sit down and write "
    "something honest know their work has a chance to be seen rather than "
    "merely counted. That is worth more than any prize. So thank you: for "
    "doing this work properly when it would be so much easier not to."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not start or end with space"
    assert text, "entry must not be empty"

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    data = OUTPUT.read_bytes()
    assert data.decode("utf-8") == text, "round-trip mismatch"
    assert len(data) == len(text.encode("utf-8")), "byte length mismatch"
    assert not data.endswith(b"\n"), "entry must not end with a newline"
    print(f"wrote {OUTPUT} ({len(text)} chars, "
          f"sha256={hashlib.sha256(data).hexdigest()})")


if __name__ == "__main__":
    main()
