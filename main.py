"""The Microwave's Best Excuse.

Writes one line to /output/entry.txt: the excuse a microwave gives when it
stops heating food but keeps spinning.

Python 3.13, standard library only. Deterministic, no network, no randomness,
no timestamps. Writes only to the absolute path /output/entry.txt.
"""

import os

LINE = (
    "I spun three full laps, beeped like I had actually cooked something, and "
    "your soup is still ice-cold, so I have decided I am a carousel now and the "
    "heating was never in my contract."
)


def main() -> None:
    line = LINE
    assert 1 <= len(line) <= 280, "line must be 1-280 characters"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
