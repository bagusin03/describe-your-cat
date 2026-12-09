"""Describe Your Cat in One Line (make.fun).

Writes a single line, at most 200 characters, describing the entrant's
cat through its looks, behaviour, or crimes, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so every
run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "At 2 a.m. my cat drops a dead moth on my pillow and waits for the "
    "praise she believes she has earned."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validate the entry before touching the output file: it must be a
    # single non-blank line of 1-140 characters. On failure, exit non-zero
    # with a message on stderr and write nothing.
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(ENTRY) <= 140:
        print(
            f"error: entry must be 1-140 characters (got {len(ENTRY)})",
            file=sys.stderr,
        )
        sys.exit(1)
    if not ENTRY.strip():
        print("error: entry must not be whitespace only", file=sys.stderr)
        sys.exit(1)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
