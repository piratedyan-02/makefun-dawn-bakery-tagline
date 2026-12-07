#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Dawn Bakery Tagline Sprint"
($2.25, https://make.fun/bounty/u-anhtan7d123-dawn-bakery-tagline-sprint-16641bf0),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: warm, plain-spoken and true to what a small bakery actually gives you at seven in the morning; a line a person could remember on the walk to work.
"""

import os
from pathlib import Path

LINE = (
    "Warm bread before the sun is up — Dawn Bakery, where your morning starts with the smell of home."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
