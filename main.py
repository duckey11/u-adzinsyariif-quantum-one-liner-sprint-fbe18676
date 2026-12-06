# makefun anchor 99e44865d709c7abf2c0d705598b6a6bfded13de round 34591658
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line, spoken by a quantum computer, to
/output/entry.txt. Pure standard library, no network, no files read
from outside this repository, deterministic.
"""

import os

LINE = (
    "I tried to ghost my entangled partner, but now we are both "
    "ignoring each other at exactly the same time, forever."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
