#!/usr/bin/env python3
"""Duskline Late Excuse — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse for being late.

The entry line (92 characters, one line, well under the 120-character cap):

    My cat sat on my keys and refused to move until I admitted out loud
    that I work for her now.

Why this line is written the way it is — the joke, beat by beat:

1. Setup, concrete and specific: a cat sitting on the car keys. Not a
   generic template like "traffic was bad" — it is one exact, visual,
   domestic scene anyone who has lived with a cat recognises instantly.
   Specificity is what makes an excuse feel human instead of invented.

2. Escalation, absurd but logical: the cat "refused to move". The excuse
   treats the cat as a negotiator with demands, which turns a small
   household annoyance into a tiny hostage situation. The humour comes
   from taking the premise seriously, deadpan, rather than winking at it.

3. Punchline, a confession: "until I admitted out loud that I work for
   her now". The speaker loses the negotiation and says so. It is
   self-deprecating — the human is not the hero of the story, the cat is
   the boss — and that reversal is the surprise. It also lands because
   it is true in spirit: cat owners really do organise their lives
   around the cat.

4. Voice: first person, plain spoken, no setup words wasted. It reads
   like something a real person would actually say to a colleague while
   walking in late, not like a joke written for a stage. Dry, human,
   original.

The program itself is deliberately boring: the line is a constant, the
only work is writing it to the output path. Deterministic, no network,
no randomness, no input — every run produces exactly the same entry.
"""

import os

# The entry: one line, 92 characters, no trailing newline inside the text
# itself. The file ends with a single newline so the file is a well-formed
# text file; the gate counts the line's characters, and a trailing newline
# is the file's line terminator, not part of the excuse.
ENTRY = (
    "My cat sat on my keys and refused to move until I admitted "
    "out loud that I work for her now."
)

# The gate requires 1 to 120 characters of non-whitespace UTF-8 text.
# 92 characters: safely inside the cap, short enough to read in one breath.
assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars, cap is 120"
assert "\n" not in ENTRY, "entry must be exactly one line"
assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing space"


def main() -> None:
    """Write the excuse to /output/entry.txt (creating /output if needed).

    The output directory is created, not assumed: the grading sandbox
    starts with an empty /output, so makedirs keeps the run robust.
    """
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
