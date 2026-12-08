#!/usr/bin/env python3
"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the formula as a single text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The formula is fixed and deterministic: the same bytes on every run.
No arguments, no network, no randomness, no wall-clock reads.
"""

import os

ENTRY = (
    "0-2s: alarm 06:00, wallet+$X, 'AI traded as I slept' - loop: win? "
    "CAPS word-by-word Anton white, yellow $/nums, low-3rd. "
    "BEATS 2-10 agent 02:00/03:30/05:00; rehooks 10s failure, 20s balance; "
    "30s 'tomorrow?' loopback. "
    "TOOLS GPT+ElevenLabs+CapCut 9:16/30fps. Same locks, new night."
)


def main() -> int:
    # Gate self-check: the sealed scorer accepts 1-280 characters only.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit("entry.txt would fail the gate: not 1-280 chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
