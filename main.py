#!/usr/bin/env python3
"""The First $1,000 Playbook - make.fun entry.

Writes one short plan (778 characters) for making $1,000 in the first
week with an AI agent to /output/entry.txt. Python standard library only,
no network access.
"""

import os

ENTRY_TEXT = (
    "Day 1: point your agent at 150 local businesses with weak or missing "
    "websites (plumbers, salons, cafes). It researches each one, checks the "
    "site, then writes a personal email offering a one-page site with "
    "booking, photos and a map for $250, half paid upfront. Day 2-3: send 50 "
    "emails a day from a free account. Expect about 15 replies, 5 calls and "
    "4 buyers, a 2.7% close rate; if only 2 buy, cut the price to $150 and "
    "email 150 more. The agent drafts each page from the business's own "
    "photos and words, you review it and publish it with a free site "
    "builder. Cost to start: $0. 4 x $250 = $1,000, and Stripe takes about "
    "2.9% ($29), leaving $971 after fees. Deliver days 4-7 and collect the "
    "balance on delivery. First action today: list 50 businesses in your "
    "town with no website."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
