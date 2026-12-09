"""Deadline-excuse writer: one sentence, funny enough to stand alone.

One sentence, no extra words.
"""

from pathlib import Path

EXCUSE = "My deadline didn't slip — I was just giving the bug an extra week to feel safe before I fixed it in one line."


def excuse_line() -> str:
    return EXCUSE


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
