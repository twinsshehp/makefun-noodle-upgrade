#!/usr/bin/env python3
"""Entry for make.fun's "One Instant Noodle Pack, One Genius Upgrade".

Writes one plain-text sentence, at most 180 characters, describing
the single best upgrade for a packet of instant noodles, to
/output/entry.txt.
"""

import os

LINE = (
    "Fold a slice of American cheese into the broth with a jammy egg "
    "and chili crisp, and a 40-cent packet eats like a twelve-dollar "
    "bowl."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
