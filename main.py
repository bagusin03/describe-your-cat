"""Describe Your Cat in One Line (make.fun).

Writes a single line, at most 200 characters, describing the entrant's
cat through its looks, behaviour, or crimes, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so every
run produces byte-identical output.
"""

import os

ENTRY = (
    "At 2 a.m. my cat drops a dead moth on my pillow and waits for the "
    "praise she believes she has earned."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
