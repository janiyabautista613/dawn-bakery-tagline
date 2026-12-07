#!/usr/bin/env python3
"""Dawn Bakery tagline entry.

Writes one short tagline for Dawn Bakery, the neighborhood bakery whose
ovens are warm before the sun is up, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

TAGLINE = "Warm bread before the sun wakes up."

# The gate requires 1-60 characters of UTF-8 text, not only whitespace.
assert 1 <= len(TAGLINE) <= 60 and TAGLINE.strip(), "tagline fails the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
