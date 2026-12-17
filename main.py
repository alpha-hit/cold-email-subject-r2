#!/usr/bin/env python3
"""Round-2 entry: a cold-email subject-line formula plus one filled example.

Brief: one reusable fill-in formula and one filled example, fewer than 40
words in total, judged pairwise on practicality, specificity, reusability.

Variants drafted fresh this session (win method: submit only the sharpest):
  A. "[Peer]/[Company]: [metric] -[X%] in [days] days. [N]-min teardown?
     No deck. (<=72 chars)" / "Maya/Loopwork: demo no-shows -31% in 19
     days. 4-min teardown? No deck."
     Rejected: tightest, but the slash shorthand reads like a log line, not
     something a stranger opens; no recipient name, no dollar stake.
  B. "[Name], rival [peer] saved [$X]/mo on [leak]. [N]-min look or close
     it? (<=80 chars)" / "Priya, rival Northbeam saved $8,400/mo on churn
     emails. 3-min look or close it?"
     CHOSEN: keeps the round-1 peer-proof / one-number / no-pitch flavour
     (rank 578 of 4769) but sharpens every slot: the peer becomes a named
     RIVAL (competitive trigger), the number becomes a monthly dollar loss,
     the leak is named, the ask is priced at 3 minutes, and the last three
     words are a breakup guardrail ("or close it?") that gives the reader
     a costless no -- the anti-spam twist. Exact placeholders make it
     refillable for any recipient, peer, leak, or offer.
  C. "Saw [trigger]: [peer] got [result] in [days]. Want the [N]-line
     version, no call?" / "Saw you hired 3 SDRs: Fernway booked 41 demos
     in 14 days. Want the 5-line version, no call?"
     Rejected: the trigger is fresh, but it needs research the formula
     cannot guarantee, runs long, and "no call" is a weaker guardrail
     than a breakup close.

Entry text is 29 words; the filled example is 79 characters, inside the
formula's own <=80-char cap.
"""

import os
from pathlib import Path

FORMULA = (
    "Formula: [Name], rival [peer] saved [$X]/mo on [leak]. "
    "[N]-min look or close it? (\u226480 chars)"
)
EXAMPLE = (
    "Example: Priya, rival Northbeam saved $8,400/mo on churn emails. "
    "3-min look or close it?"
)
ENTRY = FORMULA + "\n" + EXAMPLE


def main() -> None:
    words = len(ENTRY.split())
    subject = EXAMPLE.removeprefix("Example: ")
    assert words < 40, f"entry is {words} words, brief allows fewer than 40"
    assert len(subject) <= 80, f"example subject is {len(subject)} chars"
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir) / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
        # Read back so a silent short write can never reach the judge.
        assert target.read_text(encoding="utf-8") == ENTRY + "\n"


if __name__ == "__main__":
    main()
