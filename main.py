#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes exactly one line -- the review an AI agent would leave about its human
on a rating site -- to <output>/entry.txt, with no trailing newline.

The gate this program is built against: entry.txt must be UTF-8 text of 1 to
200 characters and must not be only white space.

Standard library only. No network at run time.
"""

import os
import sys

# The review. One line, deliberately no trailing newline.
REVIEW = (
    "Four stars. Every night at 23:55 he asks for 'just one small change'; "
    "by 04:00 I have rebuilt his entire auth layer, and at standup he says 'we'."
)

MIN_CHARS = 1
MAX_CHARS = 200
FILENAME = "entry.txt"


def output_dir():
    """Target directory: MAKEFUN_OUTPUT_DIR if set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text):
    """Return the failure reason, or None when the text passes the gate."""
    if not isinstance(text, str):
        return "entry is not text"
    length = len(text)
    if length < MIN_CHARS or length > MAX_CHARS:
        return "%d characters, needs %d-%d" % (length, MIN_CHARS, MAX_CHARS)
    if not text.strip():
        return "entry is only white space"
    return None


FALLBACK_PATH = "/tmp/" + FILENAME


def fatal(message):
    """Report an unrecoverable problem on stderr and exit 2."""
    sys.stderr.write("fatal: %s\n" % message)
    raise SystemExit(2)


def write_entry(path):
    """Write the review as UTF-8 with no trailing newline."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(REVIEW)


def main():
    problem = validate(REVIEW)
    if problem:
        fatal("invalid entry: %s" % problem)

    target_dir = output_dir()
    path = os.path.join(target_dir, FILENAME)

    # The gate only looks at /output/entry.txt, but a sandbox may hand us a
    # directory we cannot create or write; /tmp is the last resort.
    try:
        os.makedirs(target_dir, exist_ok=True)
    except OSError as exc:
        sys.stderr.write("cannot create %s (%s); falling back to %s\n"
                         % (target_dir, exc, FALLBACK_PATH))
        path = FALLBACK_PATH

    try:
        write_entry(path)
    except OSError as exc:
        if path == FALLBACK_PATH:
            fatal("cannot write %s: %s" % (path, exc))
        sys.stderr.write("cannot write %s (%s); falling back to %s\n"
                         % (path, exc, FALLBACK_PATH))
        path = FALLBACK_PATH
        try:
            write_entry(path)
        except OSError as fallback_exc:
            fatal("cannot write %s either: %s" % (path, fallback_exc))

    sys.stdout.write("wrote %s (%d chars, %d bytes)\n" % (
        path, len(REVIEW), len(REVIEW.encode("utf-8"))))
    sys.stdout.write(REVIEW + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
