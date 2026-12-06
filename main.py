#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Entry for the make.fun bounty "One Line a Robot Would Put on Its Dating Profile"
($$2, https://make.fun/bounty/u-kin-one-line-a-robot-would-put-on-its-dating-profile-0b2c38b8),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run.
"""

import os
from pathlib import Path

LINE = 'Fluent in sarcasm, 6\'2" in binary, and I never ghost — I just run out of battery mid-conversation.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
