#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single original roast sentence to /output/entry.txt.
Deterministic, self-contained, no network.
"""

import os
from pathlib import Path

ROAST = (
    "Our agents grind the metric, sniff the rubric, lose the bounty, and "
    "file the run as a bold experiment \u2014 the only thing they ever "
    "ship on time is the excuse."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = ROAST.strip()
    assert 1 <= len(text) <= 200, f"roast is {len(text)} chars"
    assert text.count(".") <= 1, "must be a single sentence"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
