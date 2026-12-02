#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one dramatic, funny line in the voice of a neglected houseplant
to /output/entry.txt. The line is a fixed constant: the program is
deterministic by construction (two runs produce byte-identical output),
makes no network calls, reads no environment secrets, and executes no
dynamic code.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "You watered the fake plant yesterday. The FAKE one. "
    "I've been dry since March, and the spider in my pot just filed for divorce."
)


def main() -> int:
    # The grader hands the program /output; locally, ENTRY_OUTPUT may
    # point elsewhere for testing. Fall back to a relative output dir
    # only if the primary path cannot be written.
    primary = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY, encoding="utf-8")
        # Read back and verify: a partial or failed write must fail
        # loudly instead of shipping a truncated entry.
        if primary.read_text(encoding="utf-8") != ENTRY:
            raise SystemExit("entry.txt did not round-trip intact")
        out = primary
    except OSError:
        fallback = Path("output") / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")
        if fallback.read_text(encoding="utf-8") != ENTRY:
            raise SystemExit("entry.txt did not round-trip intact")
        out = fallback
    print(f"wrote {out} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
