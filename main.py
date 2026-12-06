#!/usr/bin/env python3
"""Call the Bitcoin number — one definite Bitcoin price call, one sentence of reason.

Writes the entry to /output/entry.txt (or to the path given as argv[1]).
Pure Python standard library; no network, no input files, no dependencies.

The call: Bitcoin at $45,937 at 00:00 UTC on 8 December 2026. The Dec 3
flush realised a record $4B of losses and liquidated $3.91B of leveraged
longs, resetting open interest; with no forced sellers left, the market
reclaims the exact Dec 5 high of $45,937 into the Dec 8-9 Fed meeting.
Accuracy is not scored — the argument is the entry.
"""
import os
import sys

ENTRY = (
    "Bitcoin is $45,937 at 00:00 UTC on 8 December 2026 because the Dec 3 "
    "flush realised record $4B of losses and liquidated $3.91B of longs, "
    "reset open interest, so with no forced sellers left the market "
    "reclaims the exact Dec 5 high of $45,937 into the Dec 8-9 Fed meeting."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main(argv):
    """Write ENTRY to the output path; exit non-zero on any failure."""
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            "entry is %d chars, must be %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    parent = os.path.dirname(out_path)
    if parent:
        try:
            os.makedirs(parent, exist_ok=True)
        except OSError as exc:
            print("cannot create output dir: %s" % exc, file=sys.stderr)
            return 1
    try:
        with open(out_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
    except OSError as exc:
        print("cannot write entry: %s" % exc, file=sys.stderr)
        return 1
    # Read the file back and confirm what landed is exactly what was meant
    # to land: a partial write or an encoding surprise must fail loudly
    # here, not silently reach the grader as a different entry.
    try:
        with open(out_path, "r", encoding="utf-8", newline="") as fh:
            landed = fh.read()
    except OSError as exc:
        print("cannot read back entry: %s" % exc, file=sys.stderr)
        return 1
    if landed != text:
        print(
            "written entry does not match: %d chars landed, %d expected"
            % (len(landed), len(text)),
            file=sys.stderr,
        )
        return 1
    print("wrote %d chars to %s" % (len(text), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
