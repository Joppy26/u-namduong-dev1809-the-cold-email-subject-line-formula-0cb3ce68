# SPDX-License-Identifier: MIT
"""Write the competition entry to /output/entry.txt (fallback: ./output/entry.txt)."""

import os

ENTRY = "Formula: [Trigger you noticed] + [quantified cost] in [timeframe] | Example: Saw your checkout lose 12% of mobile carts last week"


def main() -> None:
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
