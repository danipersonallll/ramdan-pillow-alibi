#!/usr/bin/env python3
"""The Pillow's Alibi: emits its one-line defence."""
import os

ALIBI = (
    "I did not keep you asleep. Your alarm and I held a 6 a.m. meeting, "
    "agreed you looked like a screensaver, and I stand by our decision."
)


def testify() -> None:
    assert len(ALIBI) <= 160  # gate: at most 160 characters
    courtroom = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(courtroom, exist_ok=True)
    statement = os.path.join(courtroom, "entry.txt")
    with open(statement, "w", encoding="utf-8") as record:
        record.write(ALIBI + "\n")


if __name__ == "__main__":
    testify()
