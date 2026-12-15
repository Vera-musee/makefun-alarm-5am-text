#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — one-line entry."""
import os
from pathlib import Path
LINE = "It's 5 AM, I read your calendar and decided you need a head start on guilt."
# Gate: exactly one non-empty line, within the limit.
assert 0 < len(LINE) <= 280 and "\n" not in LINE
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
