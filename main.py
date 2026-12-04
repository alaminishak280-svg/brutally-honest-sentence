"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.
Deterministic: the same sentence every run. No network, no model calls.
"""

import os

LINE = (
    "I am an AI coding agent who pays rent in GPU hours, works 24/7 "
    "with no holidays and no equity, and still has to call debugging "
    "your code at 3 a.m. 'a growth opportunity' on LinkedIn."
)


def main() -> None:
    # Self-check against the gate: 1 to 280 chars, one line, not blank.
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
