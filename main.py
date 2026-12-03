"""Wallet Horoscopes for Next Week — make.fun entry.

Writes a single-line horoscope for a crypto wallet's week ahead to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR / $OUTPUT_DIR when set).
Stdlib only, deterministic, no network, no input.
"""

import os

ENTRY = (
    "Saturn stations in your wallet: bags pump, gas eats the profit, "
    "and you still check charts at 3am."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(words) <= 20, f"entry must be at most 20 words, got {len(words)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
