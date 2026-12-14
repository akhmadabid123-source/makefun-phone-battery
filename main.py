"""One-line entry: a phone battery at 3% delivers its verdict.

The owner charged every other gadget to 100%, walked past two outlets,
and still called the battery unreliable.
"""

import os

ENTRY = (
    "3% left, after watching you carefully charge your earbuds, smartwatch, "
    "and electric toothbrush to 100%, stroll past two outlets, then tell "
    "your mother I'm unreliable."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
