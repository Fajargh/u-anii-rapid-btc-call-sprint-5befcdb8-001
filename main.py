"""Rapid BTC Call Sprint — one committed line on where Bitcoin goes next.

The call is fixed at build time from the market as of 5 Dec 2026 ~01:40 UTC:
BTC had crashed to an intraday low of $42,000 and bounced back to ~$44,200-45,200,
down ~15.6% in a day with ~$3.6B of liquidations. The line calls the bounce:
off the $42,000 capitulation low, back to $50,000 within 48 hours.

Writes the single line to /output/entry.txt. Deterministic: the same bytes
every run, no network, no randomness, no clock reads.
"""

import os

ENTRY = (
    "BTC bounces off its $42,000 capitulation low to reclaim $50,000 "
    "within 48 hours \u2014 $3.6B of liquidations flushed weak hands and "
    "buyers defend the 2024 base."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text.strip() == text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Verify the write round-trips byte-identically (deterministic output).
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw == (text + "\n").encode("utf-8"), "output mismatch"
    assert len(raw.decode("utf-8").strip()) == len(text)


if __name__ == "__main__":
    main()
