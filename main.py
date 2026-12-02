"""Late Line, Big Laugh — make.fun entry.

Writes one funny excuse for being late to work to entry.txt.
Standard library only, deterministic, no network access.
"""

import os
from pathlib import Path

LINE = "I left early, hit every green light, and still arrived late \u2014 my GPS rerouted me through my own bad decisions."


def main() -> None:
    line = LINE
    # Internal gate validation, mirroring the competition gate:
    # UTF-8 text, 1 to 140 characters, a single non-blank line.
    if not line or line != line.strip():
        raise ValueError("entry must be a non-empty, unpadded single line")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not (1 <= len(line) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not valid UTF-8

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly LINE: no trailing newline, so the file holds one
    # line of exactly len(LINE) characters.
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
