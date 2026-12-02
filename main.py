#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry 1.

Writes one final boss name, and nothing else, to /output/entry.txt.

The program holds a single constant, the boss name, and writes it
to the output file exactly as given: no extra words, no trailing
newline, no formatting. The gate requires UTF-8 text of 1 to 60
characters, not only whitespace, so the program checks the text
against that limit before writing and refuses to write anything
that would fail it.
"""

import os
import sys

ENTRY_TEXT = "Mother of Static"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not text or len(text) > 60:
        print(f"entry text fails the gate: {len(text)} chars", file=sys.stderr)
        sys.exit(1)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}: {text}")


if __name__ == "__main__":
    main()
