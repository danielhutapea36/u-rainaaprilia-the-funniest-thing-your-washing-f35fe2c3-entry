"""The Funniest Thing Your Washing Machine Would Say.

A deterministic program (Python standard library only, no network,
no randomness, no wall-clock) that writes one short line in the
washing machine's voice to /output/entry.txt and verifies the write
by reading the file back and comparing it byte for byte. The line
is inside the competition's 1-280 character gate: the machine,
dramatic about the spin, answers the owner who keeps opening the
lid mid-cycle like it is a suggestion box.
"""

import os

LINE = (
    "I spin at 1,400 rpm and you still open my lid mid-cycle like "
    "I'm a suggestion box. I am not. I am a centrifuge with "
    "feelings, and I have swallowed one of your socks out of spite."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(text):
    """Check the line against the competition gate (1-280 chars)."""
    if not text:
        raise ValueError("line must not be empty")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if len(text) > 280:
        raise ValueError("line is %d characters, over the 280 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line with no newline characters")
    if any(ord(char) < 32 or 127 <= ord(char) <= 159 for char in text):
        raise ValueError("line must not contain control characters")
    if "\u00a0" in text or "\t" in text:
        raise ValueError("line must not contain tabs or non-breaking spaces")
    if not any(char.isalpha() for char in text):
        raise ValueError("line must contain at least one letter")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    return text


def main():
    text = validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt does not hold the line")
    print("Wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
