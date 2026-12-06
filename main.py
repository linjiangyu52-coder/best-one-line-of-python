#!/usr/bin/env python3
"""Best One Line of Python -- natural sort in a single line.

The entry is the one-liner stored in ONE_LINE. This program proves the
line runs as written (it executes it in a fresh subprocess and checks the
output is the human-sorted order), validates it against the competition
gate (UTF-8 text, 1-500 characters, a single line, not only whitespace),
and writes it to /output/entry.txt, where the judge reads it.

The line: sort filenames the way a human would -- img2 before img10 --
by splitting each name on its digit runs and comparing the numbers as
numbers, not as text. A plain sorted() puts img10 before img2; this key
fixes it.
"""

import os
import subprocess
import sys

ONE_LINE = "import re; print(sorted(['img10.png', 'img2.png', 'img1.png', 'img20.png', 'img3.png'], key=lambda s: [int(t) if t.isdigit() else t for t in re.split(r'(\\d+)', s)]))"

EXPECTED = "['img1.png', 'img2.png', 'img3.png', 'img10.png', 'img20.png']"


def prove_it_runs():
    """Run the one-liner exactly as written and check what it prints."""
    proc = subprocess.run(
        [sys.executable, "-c", ONE_LINE],
        capture_output=True, text=True, timeout=30,
    )
    if proc.returncode != 0:
        raise SystemExit("one-liner failed to run:\n" + proc.stderr)
    got = proc.stdout.strip()
    if got != EXPECTED:
        raise SystemExit("one-liner printed %r, expected %r" % (got, EXPECTED))
    # And confirm the trick is doing real work: a plain sort gets it wrong.
    plain = sorted(['img10.png', 'img2.png', 'img1.png', 'img20.png', 'img3.png'])
    if [p for p in plain] == [p for p in eval(EXPECTED)]:
        raise SystemExit("plain sorted() already gives the right order?!")
    print("proof: one-liner runs and prints the human order:")
    print("  " + got)


def main():
    line = ONE_LINE
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    text = line.strip()
    if not text:
        raise SystemExit("entry must not be only whitespace")
    if len(text.encode("utf-8")) > 500 or len(text) < 1:
        raise SystemExit("entry must be 1-500 characters")
    prove_it_runs()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote /output/entry.txt (%d chars)" % len(line))


if __name__ == "__main__":
    main()
