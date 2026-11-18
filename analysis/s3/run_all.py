"""Rebuild every section 3 chart and the text from clean data.

Run: .venv/bin/python analysis/s3/run_all.py
Order: the five analysis scripts (each writes charts/s3-*.json and analysis/s3/facts/<name>.json),
then write_text.py renders analysis/s3/takeaways.md and a reference draft analysis/s3/page_draft.md
from the facts. The page itself, content/s3.md, is hand-edited Markdown since T3.4 and is not touched.
Then run: python3 scripts/validate_charts.py
"""
from __future__ import annotations

import json

import balances
import common as c
import data_quality
import openness
import partners
import structure
import write_text


def main() -> None:
    facts = {
        "openness": openness.main(),
        "balances": balances.main(),
        "structure": structure.main(),
        "partners": partners.main(),
        "data_quality": data_quality.main(),
    }
    with open(c.OUT / "facts.json", "w", encoding="utf-8") as fh:
        json.dump(c._clean(facts, nd=None), fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    write_text.main(facts)
    print("section 3 rebuilt:", sorted(p.name for p in c.CHARTS.glob("s3-*.json")))


if __name__ == "__main__":
    main()
