"""The One-Line Laugh-Off entry.

Writes one funny line to /output/entry.txt. The line is the whole entry:
short enough to read in a breath, with the joke landing in the last words.
"""

import os

LINE = "I told my smartwatch I was fine. It called my mother."

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
