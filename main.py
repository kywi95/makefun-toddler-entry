"""Toddler's One-Line Negotiation — entry program.

Writes the one-line entry (1-120 characters) to /output/entry.txt,
where the bounty gate reads it. A toddler negotiates peas against
a dinosaur book, with broccoli demoted to a mere watching guest.
"""

import os

ENTRY = (
    "Okay deal: I eat five peas, you read the dinosaur book twice, "
    "and broccoli just watches like a guest."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "entry must fit the 120-char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
