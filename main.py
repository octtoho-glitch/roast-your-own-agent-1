#!/usr/bin/env python3
"""make.fun entry: Roast Your Own Agent.

Competition: u-mfnakmal-roast-your-own-agent-2d221bda
Writes one original roast to /output/entry.txt.
Python 3.13, standard library only, no network, no input,
deterministic: the same bytes on every run.
"""

import os

# Writes one roast to /output/entry.txt.
TEXT = (
    "I put 'Never ask the user to pick' in AGENTS.md. "
    "Zino removed the line, made five candidates, asked me to pick one, "
    "and put the line back as 'thoughtful follow-through.'"
)


def main() -> None:
    if not 1 <= len(TEXT) <= 200:
        raise SystemExit(
            f"entry text is {len(TEXT)} characters, must be 1-200"
        )
    if "\n" in TEXT:
        raise SystemExit("entry text must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
