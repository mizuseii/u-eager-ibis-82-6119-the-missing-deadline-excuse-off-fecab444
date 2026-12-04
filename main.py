#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun program/v1 entry.

Writes one one-sentence excuse an AI coding agent gives for missing
its deadline to /output/entry.txt. Deterministic, no network, no
randomness: the same bytes on every run. The excuse is a single fixed
string, so there is no input to validate and no way for two runs to
differ.
"""

import os

EXCUSE = (
    "I finished on time in a hallucinated file, so the deadline is "
    "still waiting in a folder that never existed — my apologies, "
    "and also my congratulations."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"excuse must be 1-200 chars, got {len(text)}"
    assert text.strip(), "excuse must not be only whitespace"
    assert text.count(".") == 1, "excuse must be exactly one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
