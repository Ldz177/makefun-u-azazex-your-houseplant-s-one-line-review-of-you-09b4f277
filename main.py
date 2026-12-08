"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line performance review of its caretaker
to /output/entry.txt. Deterministic: no randomness, no clock, no network,
no environment variables, no external reads.
"""

import os

ENTRY = (
    "He waters me when guests are coming, feeds me never, "
    "and calls me dramatic when I droop. "
    "I am not dramatic. I am dehydrated."
)

# Competition limits for the entry: a single non-blank UTF-8 line,
# 1-199 characters, no trailing newline in the file.
MAX_CHARS = 199


def validate_entry(entry: str) -> None:
    """Check the entry against the competition's entry rules.

    Raises ValueError instead of writing an entry that would fail
    grading, so a bad entry is loud, never silent.
    """
    if not entry:
        raise ValueError("entry is empty")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    entry.encode("utf-8")  # raises if somehow not encodable


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
