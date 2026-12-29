"""Entry for the Monday ate my alarm one-line excuse competition.

Writes a single deadpan sentence to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when that environment variable is not set).
"""

import os
from pathlib import Path

ENTRY = (
    "Monday snoozed my alarm 17 times, put my keys inside yesterday's shoe, "
    "and left me 3 percent patience, all of which I spent finding the other shoe."
)
MAX_CHARS = 160


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {output_path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
