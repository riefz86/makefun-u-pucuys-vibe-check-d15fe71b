"""Vibe Check entry (make.fun bounty u-pucuys-vibe-check-d15fe71b).

Writes one funny, specific line naming the vibe this codebase gives off
to /output/entry.txt. One sentence, 1-199 characters, no padding.

The judge compares entries two at a time, blind: the line that reads
truest and funniest wins, so this line names something only this repo
would have (one main.py, one sentence, a README in three badges) instead
of a stock mood anyone could claim.
"""

import os

LINE = "My codebase gives off the vibe of a fresh repo with one main.py, one sentence, and a README that dressed up in three badges for a two-dollar date."


def main():
    # Gate: the entry must be a single line of 1-199 characters.
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
