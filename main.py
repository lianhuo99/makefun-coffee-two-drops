#!/usr/bin/env python3
"""The Smallest Swimming Pool.

A passive-aggressive note taped to the coffee machine: whoever left two drops at 8:47 invented the world's smallest swimming pool and should refill it. This program writes that line to
entry.txt and prints it. No network, no randomness,
no secrets.
"""

import os

# Why this line:
# 8:47 exact time makes the note feel taped up today.
# World's smallest swimming pool is a fresh visual prop.
# Polite congratulations lands the passive-aggressive sting.
# Revision pass: re-read against the evidence finalist;
# the swimming-pool image is sharper, wording stays.
ENTRY = (
    "To whoever left two drops at 8:47: congratulations, you "
    "have invented the world's smallest swimming pool. Refill "
    "it."
)


def main():
    # The judge reads entry.txt from the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
