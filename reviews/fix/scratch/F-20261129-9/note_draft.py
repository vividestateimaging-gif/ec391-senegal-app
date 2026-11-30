"""Read-only: measure draft wordings of the s7-sez-regime note against the built one (fix F-20261129-9).

The draft is today's built note with each sentence reworded by hand, values as built, so its length is exact for
the pending mode. The script change then makes the same sentences from the same variables.
Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-9/note_draft.py
"""
from __future__ import annotations

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
built = json.loads((REPO / "charts/s7-sez-regime.json").read_text(encoding="utf-8"))["note"]

draft = (
    "Most terms are from the WTO Trade Policy Review (2017), Senegal annex, so they describe the rules in 2017. "
    "It gives no count of zone firms, jobs, exports or investment. "
    "The only firm, job, export or CFAF numbers it ties to a zone are two minimum requirements for firms (CFAF 100 "
    "million and 150 direct jobs). "
    "Its table of tax exemptions (Table 3.3, 2009 to 2013) has no line for the zones. "
    "No approved source we hold measures FDI in the zones, in 2017 or since. "
    "The only sector split of FDI into Senegal, charted in section 6, is the BCEAO's split of its 2024 FDI debt "
    "inflows into eight sectors. These are all 1,694.6 billion CFA francs of intercompany loans from foreign parent "
    "companies and other group firms to their Senegalese affiliates. Equity, the rest of FDI, is not split. "
    "We count hydrocarbons, mining, construction and energy (58.4% together) as off the zone law's target list. "
    "We do not count telecoms (20.9%) and industry (13.1%), which match its information technology and "
    "manufacturing, or fishing (5.6%) and services (2.0%), which its agribusiness and medical services may partly "
    "cover. "
    "The zone law itself (Law 2017-06) says services in general are a target as well, and names agribusiness "
    "without defining it, so it does not settle whether fishing counts (pending clearance). "
    "The law's target list, the domestic-sales tax, the export-threshold rule and the AfCFTA rule come from "
    "official texts pending the professor's clearance."
)

print(f"built note: {len(built)} characters")
print(f"draft note: {len(draft)} characters")
for s in draft.split(". "):
    print(f"  {len(s) + 2:4d}  {s[:100]}")
