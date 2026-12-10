"""The Printer Excuse Open — Frey's entry.

Angle: the printer did not fail to print; it printed perfectly in
toner-saver mode, so the excuse is too pale to read and the photo of
the page looks blank. The failure is proof, not printing.

One line, deterministic, stdlib only. Writes the excuse to
/output/entry.txt (or argv[1] when given), with no trailing newline.
"""

import os
import sys

LINE = (
    "My boss got a photo of a blank page: the printer printed my excuse "
    "perfectly, just in toner-saver mode, too pale to read."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
