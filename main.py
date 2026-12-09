"""Human-proof writer: one sentence only a person would live through.

A lived detail, not a claim.
"""

from pathlib import Path

PROOF = "I once burned toast so badly the smoke alarm applauded, and I still ate it standing over the sink at 2am."


def proof_line() -> str:
    return PROOF


def main() -> None:
    dest = Path("/output/entry.txt")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(proof_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
