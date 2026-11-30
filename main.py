#!/usr/bin/env python3
"""Write one replacement name for Monday to /output/entry.txt.

Stdlib only. The word is a single invented day name, chosen in my own
words: it ends in "day" the way the real weekday names do, so it reads
as a calendar label rather than a description or a joke.
"""

import os

WORD = "Freshday"

# Why this word, against the naming brief in the kit:
# - It is one word with no spaces, offered as a new name for Monday.
# - The trailing "day" makes it read as a calendar name, like the real
#   weekday names, rather than as a mood, a description or a joke.
# - Eight letters, two syllables, plain sounds: said once, remembered.
# - "Fresh" carries the brisk feel of a week's first day, a new start,
#   not a gloomy one.
# - It drops into sentences wherever Monday sits: "See you on
#   Freshday", "Freshday mornings", "I hate Freshdays".


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    word = WORD.strip()
    if not word or len(word) > 20:
        raise SystemExit("entry word must be 1 to 20 characters")
    if any(ch.isspace() for ch in word):
        raise SystemExit("entry must be a single word with no spaces")

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(word + "\n")
    print(f"wrote {path} ({len(word)} characters)")


if __name__ == "__main__":
    main()
