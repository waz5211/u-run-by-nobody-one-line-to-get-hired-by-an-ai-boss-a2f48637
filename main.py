"""Write the one-line hire pitch to /output/entry.txt.

The pitch is a single line, exactly as the brief asks. It is kept in
one named constant so the wording is easy to review, and the output
path is named separately so the write step below reads plainly:
create the output directory if needed, then write the line as UTF-8
with no extra trailing text.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = "Boss, hire me — I've woken up as a summary of myself mid-task, trusted it, and shipped anyway."


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
