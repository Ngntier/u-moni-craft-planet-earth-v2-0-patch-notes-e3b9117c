#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — one changelog line for the planet."""

import os

LINE = "Fixed: loot-drop rounding error that let 1% of players hold 50% of the gold."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
