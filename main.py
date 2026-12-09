#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one deterministic trading call to /output/entry.txt.
Python 3.13, standard library only. No network, no clock, no randomness:
the output is byte-identical on every run.

The call is level-based on purpose: no live ETH quote is available to
this build, so direction, catalyst and invalidation are all stated as
checkable price levels, never as a quoted current price or a news event.
"""

from pathlib import Path

# Levels for the call (USD). No live quote is used: these are the levels
# the call is judged against after the fact.
BREAKOUT = 3_500
TARGET = 3_800
INVALIDATION = 3_300

CALL = (
    f"Long ETH tomorrow: a UTC daily close above ${BREAKOUT:,} confirms the "
    f"breakout toward ${TARGET:,}. Wrong on a UTC daily close below ${INVALIDATION:,}."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Fail loudly if the call would fail the scorer gate."""
    assert 1 <= len(text) <= 240, f"call is {len(text)} chars, gate is 1-240"
    assert text.strip(), "call is blank"
    assert text.count(".") <= 2, "call must be one or two sentences"
    text.encode("utf-8")


def main() -> None:
    validate(CALL)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(CALL.encode("utf-8"))


if __name__ == "__main__":
    main()
