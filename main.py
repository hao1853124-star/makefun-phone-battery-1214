#!/usr/bin/env python3
"""Resignation letter from a phone battery at 3%.

The brief caps the verdict at 25 words: three specific
choices (ignored mother, filmed lunch, 12% called full),
then the resignation punchline.  The checker enforces the
word cap as well as the character gate.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 200
WORD_CAP = 25
OPENING = "3%:"
CHARGES = ("ignored your mother", "filmed lunch twice",
           "called 12% 'basically full'")
RESIGNATION = "I'm not dying, I'm resigning"


def read_entry() -> str:
    raw = ENTRY.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("BOM detected; no charge for paperwork")
    if raw.endswith((b"\n", b"\r")):
        raise SystemExit("no trailing newline; conserve energy")
    return raw.decode("utf-8")


def verdict(line: str) -> list[str]:
    problems = []
    words = line.split()
    if "\n" in line:
        problems.append("one line; the battery is fading")
    if not 1 <= len(line) <= CAP:
        problems.append(f"{len(line)} chars, cap is {CAP}")
    if len(words) > WORD_CAP:
        problems.append(f"{len(words)} words, cap is {WORD_CAP}")
    if not line.startswith(OPENING):
        problems.append("open at 3%, like a warning light")
    for charge in CHARGES:
        if charge not in line:
            problems.append(f"missing charge: {charge!r}")
    if RESIGNATION not in line:
        problems.append("the resignation must be explicit")
    if line.index(CHARGES[-1]) > line.index(RESIGNATION):
        problems.append("evidence first, resignation last")
    if line.count("%") != 2:
        problems.append("exactly two percentages: 3 and 12")
    if not line.endswith("."):
        problems.append("end with a full stop; notice served")
    if " — " not in line:
        problems.append("the dash separates evidence from resignation")
    return problems


def main() -> int:
    line = read_entry()
    problems = verdict(line)
    if problems:
        for problem in problems:
            print(f"problem: {problem}", file=sys.stderr)
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    print(f"verdict accepted: {len(line)}/{CAP} chars, "
          f"{len(line.split())}/{WORD_CAP} words, resigning")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
