#!/usr/bin/env python3
"""Entry for make.fun: One Line: The Funniest Reason You Are Running Late Today.

Writes one line to /output/entry.txt (the gate path), falling back to
./output/entry.txt when /output is not writable locally.
Gate: UTF-8 text, 1 to 200 characters, not only white space, one line.

Why it works: the excuse starts as a small act of kindness, so the
reader expects a wholesome delay. "Three flights" makes the effort
concrete before the reversal -- the couch was the narrator's own --
and the final beat doubles the cost: the same couch had to go all
the way back up, this time alone. That return trip is what truly
explains the lateness, and the last word lands the sting.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I helped a stranger carry a couch down "
    "three flights, realized it was mine, and carried it back up alone."
)


def check_gate(entry: str) -> None:
    """Raise AssertionError unless entry satisfies the output gate."""
    assert entry.strip(), "entry must not be only white space"
    assert entry == entry.strip(), "entry must not have edge white space"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= len(entry) <= 200, f"entry is {len(entry)} chars, gate allows 1-200"
    entry.encode("utf-8")  # must be UTF-8 encodable


def write_entry(entry: str) -> str:
    """Write entry to the gate path, or the local fallback. Return the path."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(entry)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    check_gate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
