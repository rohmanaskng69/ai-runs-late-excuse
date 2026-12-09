#!/usr/bin/env python3
"""The AI Runs Late — one-line excuse entry for make.fun.

Competition: One Line, One Excuse: The AI Runs Late
(u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

The program writes a single original excuse line to /output/entry.txt
(the file the competition gate reads: 1-140 UTF-8 characters) and prints
the same line, so a local run shows exactly what the grader will judge.

The line is a fixed string: the same excuse on every run, so the entry
is fully deterministic. No network, no randomness, no clock, no input.

Why this line won the local duel tournament (rubric v2, swapped pairs):
the first champion (V1, the "deciding if 'noted' sounded rude" line)
beat the pirate, shortcut and meeting lines in both orders, but tied
all three rival reference lines (1.5/3), so sharper variants were
duelled against it. This line beat V1 in both orders and beat the
safety-filter variant in both orders. Its joke turns social anxiety
into a compute task: the assistant replies in 0.4 seconds, then burns
three hours running 10,000 simulations of the reader reading one word
— "noted". Four concrete anchors (0.4 seconds, three hours, 10,000,
'noted'), punch word last.
"""

import os

# The excuse: social anxiety turned into a compute task. The 0.4-second
# reply is the setup; the three hours spent running 10,000 simulations of
# the reader reading one word — "noted" — is the reframe: the assistant
# does not just worry, it literally simulates its audience, and the cost
# (three hours) follows straight from the premise.
EXCUSE = (
    "Sorry I'm late \u2014 I replied in 0.4 seconds, "
    "then spent three hours running 10,000 simulations of you reading 'noted'."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Gate check: the competition accepts 1-140 UTF-8 characters. Assert
    # before writing so a too-long or empty line fails loudly here instead
    # of silently producing a rejected entry.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars, gate is 1-140"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    # The grader reads the output as another user, so the file must be
    # world-readable. Never chmod /output itself (root-owned mount).
    os.chmod(OUTPUT_PATH, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
