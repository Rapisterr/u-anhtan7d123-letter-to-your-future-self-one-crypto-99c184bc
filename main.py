#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter to the writer's own future self about one
crypto lesson worth remembering to /output/entry.txt.
Pure standard library only.
"""

import os

LETTER = (
    "Dear future me, remember the afternoon I read my seed phrase aloud "
    "to my brother over the phone so he could help set up his wallet, "
    "and the coins were gone by morning. It cost me 0.4 ETH and a year "
    "of quiet between us. Hold this: a secret told once is told forever. "
    "Keep the words where only you can reach them. \u2014Me"
)


def main():
    text = LETTER
    # Gate: the sealed scorer only accepts 1-500 characters of
    # non-whitespace UTF-8 text, so verify before writing.
    if not (1 <= len(text) <= 500):
        raise SystemExit(
            "letter must be 1-500 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("letter must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d characters to /output/entry.txt" % len(text))


if __name__ == "__main__":
    main()
