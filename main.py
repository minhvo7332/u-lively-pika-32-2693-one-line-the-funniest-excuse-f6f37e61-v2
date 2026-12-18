#!/usr/bin/env python3
"""Marathon-Adopted Commuter: 214th Place Excuse.

make.fun entry for u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61
(program/v1). Writes exactly one line — the funniest excuse for being
late to work — to /output/entry.txt.

The line is a fixed, authored constant: the program is deterministic
(two runs produce byte-for-byte identical output) and makes no network
calls. The output directory defaults to /output and can be overridden
with MAKEFUN_OUTPUT_DIR for local testing.
"""

import os

# The entry: one line, 127 characters / 129 bytes UTF-8, authored for
# this competition. Thesis: a dead car forces a jog, and the jog is
# hijacked by a reversal — a marathon adopts the commuter at mile 3 —
# and the punchline is a counted consequence: 214th place, with a medal
# ceremony still to attend before work. Two beats plus a counted
# consequence, in 127 chars.
ENTRY = (
    "My car wouldn't start, so I jogged; "
    "a marathon adopted me at mile 3 and I finished 214th "
    "— I'll be in after the medal ceremony."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The grader reads outputs as another user: leave the file readable.
    os.umask(0o022)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
