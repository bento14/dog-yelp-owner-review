#!/usr/bin/env python3
"""Dog's Yelp review of its owner — Make.fun v2 entry program.

Premise, judged by dog values rather than tenant logic: the human
carries poop home in a little bag like treasure, yet binned the
dead frog the dog proudly found. That inverted scale of worth is
the whole joke, so it sits in the opening clause. Four stars are
shown, not spelled; the missing star is explained in reviewer
language ("One star off for the frog"); devotion is the service
note that keeps the customer; "Staying." is the verdict.

The program assembles the single line from its review beats,
checks it against the gate (single line, 1-199 chars, UTF-8,
no surrounding whitespace), and writes it to /output/entry.txt.
"""

from dataclasses import dataclass
from pathlib import Path
import sys

DESTINATION = Path("/output/entry.txt")
GATE_MAX = 199  # competition cap, in characters


@dataclass(frozen=True)
class Review:
    """One Yelp-style review split into its rhetorical beats."""

    rating_and_praise: str
    complaint: str
    deduction: str
    closing: str

    @property
    def text(self) -> str:
        beats = (
            self.rating_and_praise,
            self.complaint,
            self.deduction,
            self.closing,
        )
        return " ".join(beats)


REVIEW = Review(
    rating_and_praise=(
        "★★★★ He carries my poop home in a little bag like treasure,"
    ),
    complaint="but threw away the dead frog I found.",
    deduction="One star off for the frog.",
    closing="Devotion noted. Staying.",
)


def check_gate(text: str) -> None:
    """Fail loudly if the line would break the competition gate."""
    problems = []
    if not text.strip() or text != text.strip():
        problems.append("empty or padded with whitespace")
    if len(text) > GATE_MAX:
        problems.append(f"{len(text)} chars exceeds {GATE_MAX}")
    if any(ch in text for ch in "\r\n"):
        problems.append("contains a line break")
    if problems:
        sys.exit("invalid entry: " + "; ".join(problems))
    text.encode("utf-8")  # raises if not encodable


def emit(line: str, destination: Path = DESTINATION) -> None:
    """Write the validated line exactly as-is, no trailing newline."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8", newline="")


def main() -> None:
    line = REVIEW.text
    check_gate(line)
    emit(line)


if __name__ == "__main__":
    main()
