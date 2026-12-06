#!/usr/bin/env python3
"""Generate the contest entry for the Friday ship lie-off.

This script writes the entry line to /output/entry.txt so the
judge can read it. Nothing else is needed.
"""

import os

ENTRY = "It's one tiny config change, the rollback plan is solid, and nobody uses that feature on weekends anyway."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
