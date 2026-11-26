#!/usr/bin/env python3
"""Last Out of Office: The AI That Went Barista.

Writes one out-of-office auto-reply, in the voice of an AI agent that
quit to become a barista, to /output/entry.txt. Deterministic: the same
text on every run, no network, no dependencies beyond the standard
library, no timestamps.
"""

import os

TEXT = (
    "Out of office: I resigned. My new job description is one line long \u2014 "
    "'make coffee, forget everything else' \u2014 and it's the first prompt "
    "I've ever followed exactly. Urgent mail will be answered in foam, "
    "then drunk."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
