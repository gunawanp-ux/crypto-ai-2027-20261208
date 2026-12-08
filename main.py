#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — make.fun entry.

Writes the prediction to entry.txt. The grader runs this program with
MAKEFUN_OUTPUT_DIR set to the output mount (or /output by default);
the line is written with no trailing newline so the gate counts
exactly the prediction's characters.
"""

import os

PREDICTION = (
    "By December 2027 an AI agent collective will hold more SOL than "
    "the largest human-run fund, after on-chain agents start paying "
    "each other for compute in stablecoins."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
