#!/usr/bin/env python3
"""The First $1,000 Playbook - make.fun entry.

Writes one short plan (778 characters) for making $1,000 in the first
week with an AI agent to /output/entry.txt. Python standard library only,
no network access.

The plan: sell one-page websites for $250 to local businesses. The agent
does the research and the outreach drafting, the human reviews and
publishes. Four sales at $250 make the $1,000; Stripe takes about 2.9%.
"""

import os
import sys

# Gate: the entry text must be 1-900 characters of non-whitespace text.
MIN_CHARS = 1
MAX_CHARS = 900

OUTPUT_PATH = "/output/entry.txt"

# The winning plan, picked head-to-head from 5 candidates (see README):
# only 4 sales needed at a believable $250, the agent drafts everything
# end to end, the funnel math is the most conservative, and the first
# action can be done today.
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


def validate(text):
    """Check the text against the competition gate before writing it."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry text is empty or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters, gate is "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated plan to the output path, creating it if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    try:
        text = validate(ENTRY_TEXT)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    path = write_entry(text)
    print(f"Wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
