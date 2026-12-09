"""Friday hotfix commit writer: one sharp line naming the break and the fix.

Names the break, names the fix.
"""

from pathlib import Path

COMMIT = "hotfix: restore login sessions wiped by the Friday deploy"


def commit_line() -> str:
    return COMMIT


def main() -> None:
    path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(commit_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
