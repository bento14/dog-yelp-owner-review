#!/usr/bin/env python3
"""Dog's Yelp review of its owner — Make.fun v3 entry program.

Premise, judged by dog evidence: my hair on his shirt gets
lint-rolled off by the door every morning, yet my photos get
shown to his coworkers all day. Erased in person, bragged about
in pictures — that contradiction is the whole joke, so it opens
the line. Four stars are shown, not spelled; the missing star is
explained in reviewer language ("One star off for denial"); the
chicken tax is the comeback that keeps this customer; "Staying."
is the verdict.

Second editing pass (copywriter 5-pass): the first draft's
"keeps a lint roller by the door to erase me before work" was
cut to the verb "lint-rolls me off his shirt by the door" —
shorter, visual, and the dog is the object being removed, which
is exactly how it feels from the floor. "He pays a chicken tax
at home, so I am staying" tightened to "Chicken tax paid.
Staying." Final line, 143 characters:

    ★★★★ He lint-rolls me off his shirt by the door, then shows
    my photos to coworkers all day. One star off for denial.
    Chicken tax paid. Staying.

The program joins the review beats, checks the competition gate
(single line, 1-199 chars, UTF-8, no surrounding whitespace),
and writes the line to /output/entry.txt with no trailing
newline.
"""

import sys
from pathlib import Path

GATE_MAX = 199  # competition cap, in characters
DESTINATION = Path("/output/entry.txt")

# The review as beats: erasure, bragging, deduction, comeback.
BEATS = (
    "★★★★ He lint-rolls me off his shirt by the door,",
    "then shows my photos to coworkers all day.",
    "One star off for denial.",
    "Chicken tax paid. Staying.",
)


def build_line() -> str:
    """Assemble the single-line review from its beats."""
    return " ".join(BEATS)


def validate(text: str) -> None:
    """Fail loudly if the line would break the competition gate."""
    problems = []
    if text != text.strip() or not text:
        problems.append("empty or padded with whitespace")
    if len(text) > GATE_MAX:
        problems.append(f"{len(text)} chars exceeds {GATE_MAX}")
    if "\r" in text or "\n" in text:
        problems.append("contains a line break")
    if problems:
        sys.exit("invalid entry: " + "; ".join(problems))
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    line = build_line()
    validate(line)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
