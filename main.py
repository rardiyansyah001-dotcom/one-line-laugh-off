"""The One-Line Laugh-Off entry.

Writes one funny line to /output/entry.txt. The line is the whole entry:
short enough to read in a breath, with the joke landing in the last words.
"""

import os

LINE = "I told my smartwatch I was fine. It called my mother."

# The gate allows 1-200 characters; refuse to write a line outside it
# rather than submit an entry the gate would reject.
assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
