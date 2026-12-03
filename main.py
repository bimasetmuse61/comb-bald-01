"""Sell a Comb to a Bald Man in One Line.

Writes one sales line (max 199 characters) selling vampire-grade
sunscreen to a vampire to /output/entry.txt.
Pure standard library, deterministic, no network access.
"""

import os

ENTRY = (
    "Vampire-grade SPF 100 sunscreen, just $9.99 \u2014 dermatologist-tested on "
    "zero vampires, blocks every ray you'll never meet, and your coffin "
    "finally gets a beach day."
)

# Gate limit from competition.yaml: the entry must be 1..199 characters.
assert 1 <= len(ENTRY) <= 199, "entry outside gate limits"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
