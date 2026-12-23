#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe — make.fun entry.

Writes a single-line, McDonald's-style cheeseburger recipe
(160 characters at most) to /output/entry.txt and prints it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# One sentence, 24 words: bun + thin patty + American cheese, the
# classic pickle / diced onion / ketchup / mustard stack, with real
# amounts and cooking verbs (toast, sear, melt) so it reads like a
# recipe rather than a slogan.
ENTRY = (
    "Toast a soft sesame bun, sear a thin 2-oz beef patty, "
    "melt American cheese over it, then stack pickles, "
    "diced onion, ketchup and mustard."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
