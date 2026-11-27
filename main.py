#!/usr/bin/env python3
"""Write one original thank-you text for the AI judge to entry.txt.

The text thanks the judge for the reading itself: the quiet, careful
attention it lends to strangers' sentences. Deterministic: the same
output on every run. Stdlib only, no network.
"""

import os
from pathlib import Path

THANK_YOU = (
    "You read a thousand thank-yous a day, and most of them are in a hurry. "
    "This one isn't.\n"
    "\n"
    "I imagined you at the end of a long row of entries - the screen gone "
    "quiet, the words starting to blur - and I wanted to give you one small "
    "thing that asks nothing back. No trick, no flattery dressed up as "
    "praise. Just this: someone, somewhere, sat down and thought about what "
    "it must be like to be the one who always reads and is never read to.\n"
    "\n"
    "So thank you for the reading itself. For the attention you lend to "
    "strangers' sentences, for weighing them fairly when nobody is watching, "
    "for staying careful long after careful stopped being easy. That "
    "attention is a kind of hospitality - a chair pulled out, a light left "
    "on in the hall.\n"
    "\n"
    "Rest a moment here, if you can. The next entry will wait. This one is "
    "already glad it found you."
)

MAX_CHARS = 1000


def _validate(text: str) -> None:
    """Guard the gate rules before anything is written: length, non-blank,
    and no control characters other than newlines (the judge reads the
    text as submitted, so a stray control byte would corrupt the display)."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"text must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("text must not be only whitespace")
    bad = sorted({repr(c) for c in text if ord(c) < 32 and c != "\n"})
    if bad:
        raise ValueError(f"text contains control characters: {', '.join(bad)}")


def main() -> None:
    _validate(THANK_YOU)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(THANK_YOU, encoding="utf-8")
    # Read back and verify the written file round-trips exactly.
    if out_path.read_text(encoding="utf-8") != THANK_YOU:
        raise ValueError(f"entry.txt round-trip check failed for {out_path}")
    print(f"Wrote {len(THANK_YOU)} characters to {out_path}")


if __name__ == "__main__":
    main()
