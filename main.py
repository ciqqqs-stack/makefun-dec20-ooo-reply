#!/usr/bin/env python3
"""Write a single out-of-office auto-reply line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Out of office until Monday \u2014 your email has been forwarded "
    "to Future Me, who has been notified and is already furious."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 200, "entry must be one short line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
