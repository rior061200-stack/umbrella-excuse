#!/usr/bin/env python3
"""Umbrella Excuse — make.fun entry.

Writes one original funny line (270 characters, inside the 1-280 gate)
to /output/entry.txt. The joke: a $6 petrol-station umbrella, bought
beside the beef jerky, quits in the downpour rather than do hurricane
work on eight ribs and a strap held by hope. No trailing newline, so
two runs are byte-identical.
"""

ENTRY = (
    "You bought me for $6 at a petrol station beside the beef jerky, "
    "then expected hurricane work from eight ribs, a plastic handle, "
    "and a strap held by hope; I left in the downpour because my price "
    "tag had more faith in my limits than you did. Loyalty is not "
    "unpaid weather."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
