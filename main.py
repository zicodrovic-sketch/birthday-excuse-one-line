"""Funniest One-Line Excuse for Forgetting a Birthday entry.

Writes exactly one funny one-line excuse to /output/entry.txt.
"""
import os

LINE = (
    "Your card has been signed and sealed in my tote bag since the 3rd, "
    "where it survived the laundry, a train ride and my own birthday, "
    "which I also forgot."
)

MAX_CHARS = 200


def validate(line):
    # The gate accepts exactly one non-blank line of at most 200
    # characters; refuse anything outside that rather than write an
    # invalid excuse.
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
    )
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
