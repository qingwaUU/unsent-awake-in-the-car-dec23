"""Awake the Whole Driveway — one-sentence unsent text entry.

Prints the exact entry, asserts it fits the 240-character cap as a
single line ending in a single terminal period, and writes it to
/output/entry.txt when that path is writable (falling back silently
to stdout-only otherwise).
"""

import os

# Exact entry, 48 characters (cap 240), one sentence.
ENTRY = "I was awake when you carried me in from the car."


def main() -> None:
    assert len(ENTRY) <= 240, f"entry exceeds 240 chars: {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert ENTRY.count(".") == 1, "entry must be one sentence with a single terminal period"
    assert ENTRY == ENTRY.strip(), "entry must have no leading/trailing whitespace"

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass

    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
