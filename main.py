"""Take Lunch — one-sentence unsent text entry.

Prints the exact entry, asserts it fits the 240-character cap as a
single line ending in a single terminal period, and writes it to
/output/entry.txt when that path is writable (falling back silently
to stdout-only otherwise).

The angle: not a deathbed or an ex, just a coworker who quietly
noticed. A sticky note kept in a wallet for three years is the
concrete object; embarrassment is why the thanks was never sent;
the final clause is the reversal — she was the only one who saw.
"""

import os

# Exact entry, 193 characters (cap 240), one sentence.
ENTRY = (
    "hey, your post-it that just said take lunch is still in my "
    "wallet three years later, and I never thanked you because I "
    "was embarrassed you were the only one at work who noticed I "
    "wasn't eating."
)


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
