#!/usr/bin/env python3
"""Entry program: emits one funny alarm-clock excuse line.

The line is fixed so every run produces byte-identical output.
It is written to /output/entry.txt when possible and always
printed to stdout.
"""

import os

LINE = "My snooze button has a dent shaped exactly like your thumb, so at 7 a.m. it ducked and took the rest of me with it."


def write_entry(path: str = "/output/entry.txt") -> bool:
    """Best-effort write of the fixed line; return success flag.

    Failure (read-only filesystem, missing permission) must never
    stop the stdout output, which is the primary channel.
    """
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        return False
    return True


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
