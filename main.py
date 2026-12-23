#!/usr/bin/env python3
"""Houseplant performance-review entry.

Writes exactly one appraisal line (1-200 UTF-8 characters) to
/output/entry.txt. Python 3, standard library only.
"""

import os
import tempfile

LINE = (
    "Rating: 2/5 — watered 3 March, abandoned 11 days for Lisbon, "
    "then promoted the fake fern to my sunny sill; I now file this "
    "review from behind the radiator."
)


def main() -> None:
    # Collapse stray whitespace so the output is one physical line, then
    # enforce the sealed gate: UTF-8 text of 1-200 characters.
    text = " ".join(LINE.split())
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    os.makedirs("/output", exist_ok=True)
    # Atomic write: temp file in the same directory, then rename, so a
    # reader never sees a half-written entry.
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        # mkstemp creates mode 0600; the grader must be able to read the
        # entry, so widen to 0644 before the atomic rename publishes it.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
