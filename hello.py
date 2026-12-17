#!/usr/bin/env python3
"""hello.py - Prints a greeting with the current timezone-aware date/time.

Usage: python3 hello.py <name>
"""

import sys
from datetime import datetime


def main() -> int:
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        print("Usage: python3 hello.py <name>", file=sys.stderr)
        return 1

    name = sys.argv[1]
    now = datetime.now().astimezone()
    formatted = now.strftime("%Y-%m-%d %H:%M:%S %Z (%z)")
    print(f"Hello {name}, right now the time is {formatted}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
