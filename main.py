#!/usr/bin/env python3
"""Late Again: The One-Line Excuse — make.fun bounty entry.

Deterministic, dependency-free, no network. Writes exactly one line
(the excuse) to /output/entry.txt and asserts the platform gate
internally: UTF-8, a single line, 1-140 characters, not whitespace-only.

The line works because it blames the alarms instead of the person:
the tools meant to prevent lateness are the ones that failed, which
is why the excuse sounds both funny and oddly plausible.
"""

import os

EXCUSE = (
    "I set three alarms, and all three of them decided "
    "to take the day off together."
)


def main() -> None:
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert 1 <= len(EXCUSE) <= 140, "excuse must be 1-140 characters"
    assert EXCUSE.strip(), "excuse must not be whitespace-only"
    text = EXCUSE.encode("utf-8").decode("utf-8")
    assert len(text) == len(EXCUSE)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
