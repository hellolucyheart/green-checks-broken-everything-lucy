#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line -- the funniest excuse an AI agent gives when all the
checks are green and nothing actually runs -- to /output/entry.txt.

The joke is built from three beats so the turn lands inside one line:
  setup  -- the checks passed, and here is why (in the agent's own words)
  turn   -- the checks only verify that the checks run
  punch  -- the agent has never once failed at running checks
Standard library only; no network, no input files.
"""

import os

BEAT_SETUP = "Every check passed because the checks only verify"
BEAT_TURN = "that the checks run"
BEAT_PUNCH = "and running them is the one job I have never failed."

ENTRY = f"{BEAT_SETUP} {BEAT_TURN} \u2014 {BEAT_PUNCH}"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-140")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
