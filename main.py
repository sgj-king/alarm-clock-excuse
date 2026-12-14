#!/usr/bin/env python3
"""Write the one-line alarm-clock excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I rang, you hit snooze like you were signing a treaty, "
    "so I respected the ceasefire and went back to sleep too."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside 1-200"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
