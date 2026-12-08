#!/usr/bin/env python3
"""One line: Solana's lowest price in USD over the next 24 hours.

Writes a single line to /output/entry.txt (or to the path given as the
first command-line argument, which exists only so the entry can be tested
locally without a sandbox). Python 3 standard library only, no network,
no input files, no randomness: the output is byte-identical on every run.

Competition: u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b
Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters, not only
white space, one line.
Judge: pairwise by a model judge, on specific exact price first, then
exactness (one number, no range, no hedge), then boldness, then a concrete
reason (a level, an event, a recent move), then tight wording.
"""

import os
import re
import sys

LINE = (
    "$52.00 - full retest of the Dec 4 crash low, "
    "oversold bounce fading fast."
)

DEFAULT_OUTPUT = "/output/entry.txt"

# Competition gate: 1-180 characters, one line, not whitespace-only.
MIN_CHARS = 1
MAX_CHARS = 180

PRICE_RE = re.compile(r"\$\d+\.\d{2}")


def checked_line():
    text = LINE
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "line is %d characters, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip() or "\n" in text:
        raise SystemExit("line must be a single line with no padding")
    prices = PRICE_RE.findall(text)
    if len(prices) != 1:
        raise SystemExit("line must contain exactly one USD price with cents")
    return text


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(checked_line())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
