#!/usr/bin/env python3
"""One-line entry for alarm-5am-text."""
import os
from pathlib import Path

LINE = "It's 5 AM, I read your calendar and decided you need a head start on guilt."


def main() -> None:
    assert 0 < len(LINE) <= 140 and "\n" not in LINE and LINE.endswith(".")
    out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
