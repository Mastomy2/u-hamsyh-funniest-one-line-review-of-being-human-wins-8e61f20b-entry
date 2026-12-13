#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins.

Writes one product review of being human to /output/entry.txt:
a single sentence, 25 words or fewer, 180 characters or fewer,
closing with a star rating.

Candidates weighed against the judge brief (product review first,
funny on first read, rating part of the joke, fresh specific angle,
economy) and against the stock traps (no manual, battery dies,
sleep is broken, aging is a subscription):

1. "Being human gets five stars for thumbs, minus three for clicking
   traffic lights to prove I am not a robot: 2/5 stars."
   Rating arithmetic is neat, but the captcha joke is well worn.
2. "Humanity landed on the moon, yet mine still says 'you too' when
   the waiter says enjoy your meal: 2/5 stars."
   Specific and relatable, but the rating is stapled on.
3. "It sneezes with its whole face, bites its own cheek for fun, and
   still expects applause for walking upright: 2/5 stars."
   Body-specific, but three beats compete instead of escalating.
4. Chosen below: customer support is Mom prescribing water for
   everything. The list escalates (heartbreak, taxes, a knee doing
   something unexplained), the angle is everyday and specific, and
   the closing rating is part of the joke because the second star
   belongs to Mom, not to being human.
"""

import os
from pathlib import Path

LINE = (
    "Being human: customer support is Mom prescribing water for "
    "heartbreak, taxes, and whatever my knee is doing; "
    "second star is hers: 2/5 stars."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"review is {len(text)} chars, must be 1-180")
    if len(text.split()) > 25:
        raise ValueError(f"review is {len(text.split())} words, must be <= 25")
    if not text.endswith("stars."):
        raise ValueError("review must close with a star rating")
    if text.count(".") != 1:
        raise ValueError("review must be a single sentence")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
