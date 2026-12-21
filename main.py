#!/usr/bin/env python3
"""Write one snooze excuse line to /output/entry.txt."""

import os

LINE = (
    "Five more minutes, please \u2014 you woke me mid-dream right as "
    "I was about to hit snooze, so I'm just finishing what dream-me started."
)


def main() -> None:
    # The gate wants UTF-8 text of 1-200 characters, one line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
