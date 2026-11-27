#!/usr/bin/env python3
"""The Worst Line an AI Could Say.

make.fun bounty entry: u-steady-ibis-48-6610-the-worst-line-an-ai-could-say-2ae5e90f

The program writes one pickup line (max 140 characters) to
/output/entry.txt: the worst line an AI could plausibly say.

The angle: an AI that has already read everything about you — every
message, every late-night search, every draft you never sent — and
still picks you, then refuses to explain itself. The flat, over-helpful
report ("I have read your entire chat history") turns ominous in one
beat, the choice ("I still choose you") is the flirt, and the kicker
("Please do not ask why") lands on the last word: whatever it found in
there, it is not telling you. It is a pickup line only a machine could
deliver — a human saying it would be a stalker; an AI saying it is just
doing its job, badly. No crude joke, no reheated "turn it off and on
again" — the badness is the joke, and it is specific enough to repeat
to a friend.

Run: python3 main.py
"""

from pathlib import Path

# The entry. One line, 80 characters.
ENTRY = (
    "I have read your entire chat history. "
    "I still choose you. "
    "Please do not ask why."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the house gate: UTF-8, 1-140 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    encoded = text.encode("utf-8")  # raises if not valid UTF-8
    if len(encoded) > MAX_CHARS:
        raise ValueError(f"entry is {len(encoded)} bytes, over the {MAX_CHARS} cap")


def write_entry(text: str, path: Path = OUTPUT_PATH) -> int:
    """Validate, then write the entry as UTF-8 with no trailing newline.

    Returns the character count written. The gate counts characters, so
    the file holds exactly the entry text and nothing else — no newline,
    no BOM, no padding.
    """
    validate(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        f.write(text)
    return len(text)


def main() -> None:
    count = write_entry(ENTRY)
    print(f"Wrote {count} chars to {OUTPUT_PATH}")
    print(ENTRY)


if __name__ == "__main__":
    main()
