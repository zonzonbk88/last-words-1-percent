#!/usr/bin/env python3
"""Last Words at 1 Percent — the funniest last words a phone could say
as its battery hits 1%."""

import os

LINE = "Confession: I faked 100% this morning \u2014 I've been lying about my battery since 87%."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "output"
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
