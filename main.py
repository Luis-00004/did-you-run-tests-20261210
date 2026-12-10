#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest 'Did You Run the Tests?' Excuse.

Writes exactly one line (no trailing newline) to the output path given as
argv[1] (default /output/entry.txt), creating the parent directory if
needed. Stdlib only, deterministic.
"""

import os
import sys

LINE = "I ran the tests on the tests \u2014 they all passed. The code is still untested, but the tests are in excellent shape."


def main() -> int:
    # The punchline hinges on the em dash separating setup from payoff:
    # "I ran the tests on the tests" must come first, then the payoff
    # about the tests passing while the code stays untested. Guard the
    # structure, not just the length, so a stray edit can't silently
    # flatten the joke.
    parts = LINE.split("\u2014")
    if len(parts) != 2:
        raise SystemExit("LINE must contain exactly one em dash")
    if "tests on the tests" not in parts[0]:
        raise SystemExit("LINE setup must run the tests on the tests")
    if "they all passed" not in parts[1] or not parts[1].endswith("in excellent shape."):
        raise SystemExit("LINE payoff must end with the tests in excellent shape.")
    if not (1 <= len(LINE) <= 140):
        raise SystemExit(f"LINE length {len(LINE)} out of range 1-140")
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise SystemExit("LINE must be a single non-whitespace line")
    # Assert BYTES, not chars: the em dash is 3 bytes in UTF-8, so
    # swapping it for an ASCII hyphen would still pass the 113-char
    # check while changing the exact bytes the judge tie-breaks on.
    # This tripwire catches silent encoding drift.
    if len(LINE.encode("utf-8")) != 115:
        raise SystemExit(f"LINE byte length {len(LINE.encode('utf-8'))} != 115")
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as f:
        f.write(data)
    with open(out, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("verification failed: written bytes differ from LINE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
