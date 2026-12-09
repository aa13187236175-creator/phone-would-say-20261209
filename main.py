#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun entry.

Writes the funniest one line a phone would say if it could talk to
/output/entry.txt.
"""

import os

LINE = ("Oh great, another 2 a.m. doomscroll session — I've been at 4% "
        "for an hour and you still won't plug me in, but sure, I'm the "
        "one with the battery problem.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
