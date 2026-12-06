"""Worst sentence in a code review.

Writes a single sentence -- the worst thing you could hear in a code
review -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is fixed and deterministic: the same text on every run.
"""

import os
import stat

ENTRY = (
    "Ship it, said the tech lead leaving in ten minutes with the only "
    "laptop that can revert this, and the rollback plan is a sticky note "
    "on his monitor."
)

MAX_CHARS = 280


def validate(text):
    """Gate: UTF-8 text, 1-280 chars, not whitespace only, one line."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def write_entry(text, out_dir):
    """Write text directly to entry.txt (no tempfile: the collector
    must be able to read it, so mode 0644, no mkstemp)."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(text, out_dir)


if __name__ == "__main__":
    main()
