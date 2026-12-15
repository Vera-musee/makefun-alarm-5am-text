#!/usr/bin/env python3
"""Alarm clock text at five: calendar read, guilt delivered early."""
import os
from pathlib import Path
LINE = "It's 5 AM, I read your calendar and decided you need a head start on guilt."
assert 0 < len(LINE) <= 140 and LINE.endswith(".")  # alarm gate
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
