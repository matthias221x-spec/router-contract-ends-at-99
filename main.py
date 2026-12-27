#!/usr/bin/env python3
"""The router explains itself at ninety-nine percent.

A download that dies at the last percent deserves a bureaucratic
excuse, not an apology: the router treats the final stretch as
unpaid labour nobody ever agreed to cover.
"""

import os

CONTRACT = "I'm a router, not a finisher: at 99% my contract ends,"
LAST_PERCENT = "and the last percent was an unpaid internship."
MAX_CHARS = 180


def excuse() -> str:
    line = f"{CONTRACT} {LAST_PERCENT}"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars over {MAX_CHARS}"
    assert "\n" not in line
    return line


def deliver(line: str) -> None:
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(line + "\n")


if __name__ == "__main__":
    finished = excuse()
    deliver(finished)
    print(finished)
