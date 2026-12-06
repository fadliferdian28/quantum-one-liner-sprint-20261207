#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. No input, no network, no side effects beyond the one file.
"""

import os

LINE = (
    "The bug both exists and doesn't exist, so I fixed it by never "
    "looking at it \u2014 quantum debugging, where the only passing "
    "test is the one you don't run."
)


def main() -> int:
    # The gate allows 1-280 characters; fail loudly instead of
    # silently shipping an invalid line.
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
