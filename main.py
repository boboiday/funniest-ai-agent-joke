#!/usr/bin/env python3
"""One-liner entry: the funniest AI agent joke.

Writes a single joke line to /output/entry.txt and prints it.
Standard library only, no network, deterministic output.
"""

import os
import sys

JOKE = "My AI agent said sorry for the error, then re-sent the same wrong answer in bold."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = JOKE.strip()
    if not line or "\n" in line or "\r" in line:
        print("error: joke must be exactly one non-empty line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 280:
        print("error: joke must be 1-280 characters", file=sys.stderr)
        return 1
    line.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
