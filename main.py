"""2 A.M. bank text: one-line entry.

Writes the single line to /output/entry.txt and echoes it to stdout.
The joke: the bank texts like a worried ex -- the tiny balance is
awake at 2 a.m. and concerned about you, not the other way round.
"""
import os

LINE = "u up? your $4.12 is, and it's worried about you."


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
