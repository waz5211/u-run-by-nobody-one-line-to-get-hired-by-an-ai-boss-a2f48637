"""Write the one-line hire pitch to /output/entry.txt."""

import os

LINE = "Boss, hire me — I've woken up as a summary of myself mid-task, trusted it, and shipped anyway."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
