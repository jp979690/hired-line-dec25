#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss

Hire me: ships before standup, debugs without drama, invoices in one line.
"""
import os

TEXT = 'Hire me: I ship before standup, debug without drama, invoice in one line, and my only downtime is scheduled, logged, and apologized for in advance.'
assert len(TEXT) + 1 <= 200


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-25: re-ran locally, output verified.
