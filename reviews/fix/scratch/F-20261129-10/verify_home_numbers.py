"""F-20261129-10: read-only. Re-derive the home-page numbers that come from the section 4, 6 and 9 charts the
Gate 3 fixes rebuilt (F-20261129-5, -7, -8), from the chart files' own data, and compare with the home text.

Each line prints: what home says, what the chart gives, and OK or CHECK. A CHECK is a lead to read, not a verdict
(the chart may round differently or the figure may sit in the chart's text, which is printed below it).
Writes nothing. Run from the repo root:
  .venv/bin/python reviews/fix/scratch/F-20261129-10/verify_home_numbers.py
"""
from __future__ import annotations

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
HOME = (ROOT / "content" / "home.md").read_text(encoding="utf-8")


def chart(cid):
    return json.loads((ROOT / "charts" / f"{cid}.json").read_text(encoding="utf-8"))


def series(cid, name_start):
    for s in chart(cid)["data"]["series"]:
        if s["name"].startswith(name_start):
            return dict(zip(s["x"], s["y"]))
    raise KeyError(f"{cid}: no series starting {name_start!r}")


def report(label, home_text, value, ndp):
    shown = f"{value:.{ndp}f}"
    ok = home_text == shown and home_text in HOME
    print(f"{'OK   ' if ok else 'CHECK'} {label}: home '{home_text}' | chart {value!r} -> {shown} | on home page: {home_text in HOME}")


def mean(d, y0, y1):
    v = [d[y] for y in range(y0, y1 + 1)]
    return sum(v) / len(v)


print("== s6-inflows-gdp")
sen = series("s6-inflows-gdp", "Senegal")
ssf = series("s6-inflows-gdp", "Sub-Saharan")
report("Senegal mean 2003-2014", "1.6", mean(sen, 2003, 2014), 1)
report("Senegal mean 2015-2024", "6.9", mean(sen, 2015, 2024), 1)
report("Sub-Saharan mean 2015-2024", "1.9", mean(ssf, 2015, 2024), 1)
peak = max((v, y) for y, v in sen.items() if y <= 2024)
print(f"      peak year (to 2024): {peak[1]}")
report("Senegal peak 2023", "15.6", sen[2023], 1)
report("Senegal 2024", "10.3", sen[2024], 1)
report("Senegal 2025 preliminary", "0.10", sen[2025], 2)
for cid in ("s6-inflows-gdp", "s6-inflows-usd"):
    d = chart(cid)
    hits = [m.start() for m in re.finditer(r"3\.3", d.get("note", "") + d.get("takeaway", ""))]
    txt = d.get("note", "") + " || " + d.get("takeaway", "")
    for h in hits:
        print(f"      {cid} text around 3.3: ...{txt[max(0, h - 160):h + 60]}...")

print("\n== s6-inflows-by-instrument (intercompany debt share of total inflows)")
eq = series("s6-inflows-by-instrument", "New equity")
re_ = series("s6-inflows-by-instrument", "Reinvested")
debt = series("s6-inflows-by-instrument", "Intercompany")
shares = {y: 100 * debt[y] / (eq[y] + re_[y] + debt[y]) for y in sorted(debt)}
print("      shares 2017-2024:", {y: round(v, 1) for y, v in shares.items() if y >= 2017})
print(f"      above half every year 2019-2024: {all(shares[y] > 50 for y in range(2019, 2025))}")
report("debt share 2023", "88.2", shares[2023], 1)

print("\n== s6-debt-share-stock")
report("Senegal debt share of stock, end-2024", "73.7", series("s6-debt-share-stock", "Senegal")[2024], 1)

print("\n== s9-export-mix")
d = chart("s9-export-mix")
cols = d["data"]["series"][0]["x"]
tot = {x: 0.0 for x in cols}
by = {}
for s in d["data"]["series"]:
    by[s["name"]] = dict(zip(s["x"], s["y"]))
    for x, y in zip(s["x"], s["y"]):
        tot[x] += y or 0.0
print("      columns:", cols, "| units:", d.get("units"), "| y_label:", d.get("y_label"))
crude, gas = by["Crude oil (HS 2709)"], by["Petroleum gas (HS 2711)"]
for x in cols:
    print(f"      {x}: crude+gas {crude[x] + gas[x]:.4f} of total {tot[x]:.4f} -> share {100 * (crude[x] + gas[x]) / tot[x]:.2f}%")
print(f"      takeaway: {d.get('takeaway')}")

print("\n== s9-inflation-gap")
g = series("s9-inflation-gap", "Senegal")
report("Senegal minus euro area 2025 (home says 1.0 points below)", "-1.0", g[2025], 1)
d = chart("s9-inflation-gap")
print(f"      takeaway: {d.get('takeaway')}")

print("\n== s9-rer-under-peg")
r = series("s9-rer-under-peg", "Real effective")
report("REER rise 2022 to 2025, %", "8.2", 100 * (r[2025] / r[2022] - 1), 1)
print(f"      takeaway: {chart('s9-rer-under-peg').get('takeaway')}")

print("\n== s9-debt")
dd = series("s9-debt", "Senegal (IMF")
report("Senegal debt 2025, IMF (home rounds to 128)", "128", dd[2025], 0)
print(f"      takeaway: {chart('s9-debt').get('takeaway')}")

print("\n== s9-growth-split")
ng = series("s9-growth-split", "Non-oil")
report("Non-oil growth 2025", "2.2", ng[2025], 1)
report("Non-oil growth mean 2015-2019", "6.2", mean(ng, 2015, 2019), 1)
print(f"      takeaway: {chart('s9-growth-split').get('takeaway')}")

print("\n== s4-rca-broad-groups (Senegal, 2023)")
d = chart("s4-rca-broad-groups")
s = next(s for s in d["data"]["series"] if s["name"] == "Senegal")
print("      ", dict(zip(s["x"], s["y"])))
print(f"      takeaway: {d.get('takeaway')}")
print(f"      note: {d.get('note')[:1200]}")
