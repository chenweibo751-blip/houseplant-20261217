#!/usr/bin/env python3
"""Day seven: the houseplant has started keeping evidence.

Revision: naming names is the final threat, kept last.
"""

import os
from pathlib import Path

ENTRY = (
    "Day seven without water: I've dropped two leaves as evidence, "
    "told the cactus everything, and it still looks smug. "
    "Water me before I start naming names."
)
CAP = 160


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= CAP, len(text)
    assert "\n" not in text
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        folder = Path("/output")
    else:
        folder = Path(__file__).resolve().parent / "output"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
