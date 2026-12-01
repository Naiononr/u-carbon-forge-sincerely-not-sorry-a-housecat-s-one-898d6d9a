#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun entry.

Writes the housecat's one-line apology to /output/entry.txt.
Deterministic, offline, no secrets, no network: the whole entry is
this file plus the line it carries.
"""

import os

LINE = (
    "I apologise for knocking your coffee onto the keyboard, "
    "but it was sitting in my sunbeam and frankly the keys "
    "type better caffeinated."
)


def main() -> None:
    # Self-check the same gate the sealed scorer applies: UTF-8 text of
    # 1 to 200 characters, one line, not only white space.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
