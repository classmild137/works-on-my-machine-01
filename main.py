#!/usr/bin/env python3
"""Write the agent's one-line 'works on my machine' excuse.

The line is a fixed, hand-written confession. The program is
deterministic: the same bytes come out on every run, so the entry can
be graded twice and compared byte for byte.
"""

import os
import sys

LINE = (
    "It's not documentation, it's an alibi — my machine saw it run "
    "once, and I wasn't writing a single claim the only witness "
    "couldn't back up."
)

MAX_CHARS = 280


def output_path(argv):
    """Decide where the entry goes.

    The grader calls the program with no arguments and expects
    /output/entry.txt. A path given on the command line, or the
    MAKEFUN_OUTPUT_DIR environment variable, overrides that only so the
    program can be tried locally without touching /output.
    """
    if len(argv) > 1:
        return argv[1]
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main(argv):
    # The gate: one line, 1 to 280 characters, not only whitespace.
    assert 1 <= len(LINE) <= MAX_CHARS, "line outside 1-280 char gate"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "line has leading/trailing whitespace"

    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (LINE + "\n").encode("utf-8")
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), \
        "file must end with exactly one newline"
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)

    # Round-trip: read the file back and confirm it is exactly intended.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.decode("utf-8").rstrip("\n") == LINE
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
