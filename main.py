"""Somebody's Little Brother — one-sentence unsent text entry.

Prints the exact entry, asserts it fits the 240-character cap as a
single line ending in a single terminal period, and writes it to
/output/entry.txt when that path is writable (falling back silently
to stdout-only otherwise).

The angle: not a deathbed or an ex, just an older sibling who moved
out years ago. A library card in mom's junk drawer is the concrete
object; the ache saved for the final clause is not missing a person
so much as missing who you got to be next to them.
"""

import os

# Exact entry, 130 characters (cap 240), one sentence.
ENTRY = (
    "hey, I found your old library card in mom's junk drawer this "
    "morning and just stood there missing being somebody's little "
    "brother."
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
