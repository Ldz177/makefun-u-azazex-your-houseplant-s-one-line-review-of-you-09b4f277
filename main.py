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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
