#!/usr/bin/env python3
"""Write one punchy, original one-line excuse for being late to work.

The line is fixed and deterministic: a single best line chosen after
mock-judging several candidates against the published judge brief
(funny twist, original, punchy, everyday workplace setting).
Stdlib only. Writes to /output/entry.txt when that directory exists,
otherwise to ./output/entry.txt, otherwise prints to stdout.
"""

import os

LINE = "Sorry I'm late \u2014 my laptop updated itself at 8:59 and then asked me to rate the experience."


def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
