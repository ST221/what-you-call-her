"""Writes a cat's excuse for knocking a vase off the shelf to entry.txt.

Not gravity, not physics: the cat claims it did its owner a favour, because
it has been listening to the phone calls, and the last words say how much.
"""

import os
from pathlib import Path

MAX_CHARS = 280

LINE = "That was the vase your mother gave you, and I've heard what you call her after you hang up."


def problems(line: str) -> list[str]:
    """Lists what is wrong with the line; empty means it may be entered."""
    found = []
    if not line.strip():
        found.append("the line is empty")
    if len(line) > MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if len(line.splitlines()) != 1:
        found.append("the line must be one line")
    return found


def main() -> None:
    found = problems(LINE)
    if found:
        raise SystemExit("line refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
