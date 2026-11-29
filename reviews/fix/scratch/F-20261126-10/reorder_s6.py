"""One-off page-order change for F-20261126-10 (content/s6.md). Page order only, no number changes.

Usage: .venv/bin/python reviews/fix/scratch/F-20261126-10/reorder_s6.py
Moves lines as they are, so no existing sentence or number is retyped:
  1. The "## How we rank FDI" block (heading, both paragraphs, both tables) leaves the top of the page.
     A short statement of the rank rule (two sentences, plus a pointer) takes its place at the end of the
     intro, so the rule still comes before the first rank (in the 6.1 answer).
  2. Inside the moved block the rank table comes first and the rank rule table right after it. The block goes
     just before "## A note on the data", so the rank rule table is the last chart on the page and the data
     note stays the closing section, as on the other pages.
  3. [[chart:s6-inflows-gdp]] moves up to sit right after the 6.1 answer paragraph.
Refuses to run if the page is not in the old order, so it cannot apply twice.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PAGE = ROOT / "content" / "s6.md"

# The rule (DECISIONS.md D7) in two sentences, then a pointer. Its numbers are the ones the old "How we rank FDI"
# paragraphs already gave, and each is in the chart the sentence cites (scripts/check_cited_numbers.py checks).
RULE = (
    "Our rank rule leaves out economies with fewer than 1 million people and the 24 financial centres and "
    "investment hubs that UNCTAD names, but keeps the United Kingdom, which UNCTAD calls both a large market and "
    "an investment hub (s6-rank-exclusions). Every rank is also given for all economies, and 1 is always the "
    "highest value relative to GDP (s6-rank-table). The rank rule table near the end of the page shows who is "
    "left out, and why (s6-rank-exclusions)."
)

RANK_HEAD = "## How we rank FDI"
FIRST_Q = "## 6.1 "
NOTE_HEAD = "## A note on the data"
EXCL = "[[chart:s6-rank-exclusions]]"
TABLE = "[[chart:s6-rank-table]]"
INFLOWS = "[[chart:s6-inflows-gdp]]"


def index_of(lines, prefix):
    hits = [i for i, line in enumerate(lines) if line.startswith(prefix)]
    if len(hits) != 1:
        sys.exit("expected one line starting %r, found %d, nothing changed" % (prefix, len(hits)))
    return hits[0]


def main():
    lines = PAGE.read_text(encoding="utf-8").split("\n")
    r, q, n = index_of(lines, RANK_HEAD), index_of(lines, FIRST_Q), index_of(lines, NOTE_HEAD)
    if not r < q < n:
        sys.exit("page is not in the old order (rank block before 6.1), nothing changed")
    if lines.count(EXCL) != 1 or lines.count(TABLE) != 1 or lines.count(INFLOWS) != 1:
        sys.exit("expected each moved chart placed once, nothing changed")

    # 1. cut the rank block out, the rule statement takes its place
    block = lines[r:q]
    while block and not block[-1].strip():
        block.pop()
    # 2. rank table first, the rank rule table right after it
    i_excl, i_table = block.index(EXCL), block.index(TABLE)
    if not i_excl < i_table:
        sys.exit("rank block is not in the old order, nothing changed")
    block[i_excl], block[i_table] = TABLE, EXCL
    lines = lines[:r] + [RULE, ""] + lines[q:]

    # 3. the inflows chart moves up, right after the 6.1 answer paragraph
    old = lines.index(INFLOWS)
    del lines[old]
    if not lines[old].strip() and not lines[old - 1].strip():
        del lines[old]  # the blank line that followed the chart
    a = index_of(lines, FIRST_Q) + 1
    while not lines[a].strip():
        a += 1
    end = a
    while lines[end].strip():
        end += 1
    lines = lines[:end] + ["", INFLOWS] + lines[end:]

    # 2, continued. the rank block goes just before the data note
    n = index_of(lines, NOTE_HEAD)
    lines = lines[:n] + block + [""] + lines[n:]

    PAGE.write_text("\n".join(lines), encoding="utf-8")
    print("content/s6.md reordered")


if __name__ == "__main__":
    main()
