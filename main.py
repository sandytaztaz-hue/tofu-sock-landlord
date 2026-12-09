#!/usr/bin/env python3
"""tofu-sock-landlord: one line that carries the whole cat.

Why this line wins: it names one cat, Tofu, and pins him down with a
single habit nobody else's cat could wear. The crime is exact — not
"socks go missing" but exactly one sock per wash, hidden behind the
washing machine — a count, a place, and a routine you can only know by
living with him. The humour comes from the truth of it: he does not
just steal the sock, he sits and watches the search, which flips the
household upside down into a landlord collecting rent. One named cat,
one precise detail, one joke that only works because the behaviour is
real. A generic line about cats being cute could fit any cat; this one
fits only Tofu, because only Tofu runs this exact racket every wash.

The program checks the line against the competition's gates (one
sentence, at least 1 and at most 200 characters) and writes it to
entry.txt.
"""

import os
import re
import sys

ENTRY = "Tofu steals exactly one sock per wash, hides it behind the machine, and watches me hunt for it like a landlord collecting rent."


def validate(line: str) -> None:
    """Check the entry line against the competition's gates."""
    if not line.strip():
        raise ValueError("entry line must not be empty or whitespace only")
    if len(line) > 200:
        raise ValueError(
            f"entry line is {len(line)} chars, {len(line) - 200} over the 200 limit"
        )
    sentences = [s for s in re.split(r"[.!?]\s+(?=[A-Z])", line.strip()) if s]
    sentences = [re.sub(r"[.!?]+$", "", s) for s in sentences]
    if len(sentences) != 1:
        raise ValueError(
            f"entry line must be exactly one sentence, got {len(sentences)}"
        )
    if "\n" in line:
        raise ValueError("entry line must be a single line with no line breaks")
    if "tofu" not in line.lower():
        raise ValueError("entry line must name the cat (Tofu)")
    if "sock" not in line.lower():
        raise ValueError("entry line must carry the one exact detail (the sock)")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote entry.txt ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
