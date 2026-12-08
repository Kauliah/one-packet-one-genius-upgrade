#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (at most 180 characters) naming the single
best real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.
"""

import os

SENTENCE = (
    "Toast the dry noodle block in the empty pot until it smells like "
    "popcorn, then bloom the sachet in that nutty oil so every strand "
    "tastes roasted before the broth even touches it."
)


def main() -> None:
    # Self-check against the sealed gate: UTF-8, 1-180 chars, one sentence.
    assert 1 <= len(SENTENCE) <= 180, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
