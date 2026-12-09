"""Cat's-eye review writer: one line, in the cat's own voice.

Kept to a single line on purpose.
"""

from pathlib import Path

REVIEW = "Two stars. The food arrives late, the lap is often unavailable, and the human keeps leaving to stare at a smaller screen. I live here anyway."


def review_text() -> str:
    return REVIEW


def write_entry() -> Path:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(review_text(), encoding="utf-8")
    return destination


if __name__ == "__main__":
    write_entry()
