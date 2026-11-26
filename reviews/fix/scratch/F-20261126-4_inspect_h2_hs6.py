"""F-20261126-4 scratch: are the six-digit texts in the UN Comtrade HS 2002 reference self-contained, or just 'Other'?

Run: .venv/bin/python reviews/fix/scratch/F-20261126-4_inspect_h2_hs6.py
Read-only.
"""
import json
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parents[3]
ref = json.load(open(ROOT / "data" / "raw" / "comtrade" / "T1.2_comtrade_reference_H2.json", encoding="utf-8"))["results"]
d = {str(r["id"]): r for r in ref}
leads = ["271000", "270900", "710812", "280920", "120220", "030379", "252329", "251020", "261400", "210410", "100640",
         "870323", "100110", "300490", "890510", "190190", "170199", "870421", "670420", "160419", "720449", "250100", "310530"]
for c in leads:
    r = d.get(c)
    print(c, "|", r["text"] if r else "MISSING", "| parent", r.get("parent") if r else None, "| aggrlevel", r.get("aggrlevel") if r else None)
six = [r for r in ref if len(str(r["id"])) == 6]
random.seed(3)
print("--- 15 random six-digit texts ---")
for r in random.sample(six, 15):
    print(r["id"], "|", r["text"])
print("--- six-digit texts whose name part is a single word ('Other' style):", sum(1 for r in six if len(r["text"].split(" - ", 1)[-1].split()) == 1))
print("--- chapters (2-digit) sample ---")
for c in ["03", "10", "12", "25", "27", "87"]:
    print(c, "|", d[c]["text"])
