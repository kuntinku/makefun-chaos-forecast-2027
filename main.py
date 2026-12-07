#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun entry.

Writes a single vivid forecast to /output/entry.txt: by 2027 the crisis
is so deep that a single egg costs $9, the ATM refuses you before you
even type, and rent is due in Bitcoin.
"""

import os

ENTRY = (
    "By 2027, one egg costs $9, the ATM says 'insufficient funds' "
    "before you type, and rent is due in Bitcoin."
)

# The competition gates entry.txt at 1-140 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 140


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
