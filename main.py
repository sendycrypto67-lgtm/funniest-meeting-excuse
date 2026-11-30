#!/usr/bin/env python3
"""The funniest excuse for skipping a meeting.

Writes one line to /output/entry.txt: a deadpan excuse in which the
speaker's calendar has double-booked them with their own nap, and the
nap, having seniority, wins. Standard library only, no network,
deterministic output.
"""

import os

LINE = "Can't make the meeting, my calendar double-booked me with my own nap and the nap has seniority."

MIN_LENGTH = 1
MAX_LENGTH = 140
ENTRY_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    assert MIN_LENGTH <= len(text) <= MAX_LENGTH, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "meeting" in text.lower(), "the line must be an excuse for skipping a meeting"
    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "wb") as f:
        f.write(data)
    with open(ENTRY_PATH, "rb") as f:
        assert f.read() == data, "written entry must be byte-identical"


if __name__ == "__main__":
    main()
