#!/usr/bin/env python3
"""The First $1,000 Playbook — writes the entry text to /output/entry.txt.

Stdlib-only and deterministic. Honors OUTPUT_DIR when set; falls back to
./entry.txt when /output cannot be created or written.
"""

import os
import sys

ENTRY = """Day 1: Pick plumbers + HVAC firms in two towns. Agent lists 320 with 4+ stars, unanswered Google reviews, no booking link, and drafts each a free sample reply to their worst review.

Days 2-4: Send ~110/day via site contact forms/DMs (phone the warmest): 'I drafted this reply: want the full pack?' Agent personalises, tracks, follows up. Assume only 10% reply: ~32 replies, 20 calls, 8 pay (2.5% overall).

Offer, $179: Google cleanup, 20 review replies, one-page booking site, missed-call text-back scripts. Agent builds in ~2 hrs; you check 20 min. 50% deposit before work; balance on same-day delivery, last delivery Day 6 so card settles by Day 7.

Days 4-7: Deliver 2/day as deposits land. 8 x $179 = $1,432, minus ~3% fees = ~$1,389. Even 6 sales = ~$1,042 after fees, so most outreach can fail.

Start cost: $0; buy nothing until first deposit. Day 7: ask for a referral + $29/mo service."""


def main() -> int:
    text = ENTRY + "\n"
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
