"""r5_report: build reviews/verify-report.md from the T6.3/T5.1 check outputs.

Inputs (all under reviews/wave6/scratch/):
  r5_out_<block>.json   rows written by r5_lib.Log (where, shown, derived, raw, status, note)
  r5_manual.json        hand-checked rows in the same shape, plus "kind" (headline, citation, rule)
  r5_report_head.md     free text for the top of the report (summary of findings, written by hand)
Run from the repo root: .venv/bin/python reviews/wave6/scratch/r5_report.py
"""
import glob
import json
import os

ROOT = os.getcwd()
SCR = os.path.join(ROOT, "reviews", "wave6", "scratch")
OUT = os.path.join(ROOT, "reviews", "verify-report.md")

BLOCK_ORDER = ["home", "s1", "s1_text", "s2_macro", "s2_poverty", "s2_gov", "s2_text", "s3", "s3_baci", "s3_text", "s4", "s4_hs4", "s4_text", "s5", "s5_text",
               "s6", "s6_imf", "s6_text", "s7", "s7_text", "s9", "s9_trade", "s9_monthly", "s9_text", "s9_text2", "gravity", "gravity2", "gravity_text", "app", "rules", "headline"]
SKIP = {"s9_ansd"}  # stale output of an earlier ANSD parser run (superseded by s9_monthly)

rows = []
for f in sorted(glob.glob(os.path.join(SCR, "r5_out_*.json"))):
    block = os.path.basename(f)[len("r5_out_"):-len(".json")]
    if block in SKIP:
        continue
    try:
        data = json.load(open(f))
    except Exception:
        continue
    if not isinstance(data, list) or not data or not isinstance(data[0], dict) or "status" not in data[0]:
        continue
    for r in data:
        r["block"] = block
        rows.append(r)
man = os.path.join(SCR, "r5_manual.json")
if os.path.exists(man):
    for r in json.load(open(man)):
        r.setdefault("block", r.get("kind", "manual"))
        rows.append(r)


def order(r):
    b = r["block"]
    return (BLOCK_ORDER.index(b) if b in BLOCK_ORDER else len(BLOCK_ORDER), b)


rows.sort(key=order)
cnt = {}
for r in rows:
    cnt[r["status"]] = cnt.get(r["status"], 0) + 1


def cell(x):
    s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, default=str)
    s = s.replace("|", "/").replace("\n", " ")
    return s if len(s) <= 400 else s[:397] + "..."


head = ""
hp = os.path.join(SCR, "r5_report_head.md")
if os.path.exists(hp):
    head = open(hp, encoding="utf-8").read().strip() + "\n\n"

n = len(rows)
lines = []
lines.append("# Verify report: full recheck before freeze (T6.3, part T5.1)")
lines.append("")
lines.append("Checker: independent number verifier (fresh session, own code under `reviews/wave6/scratch/r5_*.py`). Dates: 2026-12-09 to 2026-12-10 (three runs, resumed after usage limits).")
lines.append("Scope: every number on the site in `content/*.md`, `analysis/*/takeaways.md`, `charts/*.json` (data, ranks, takeaway, note) and page text in `app/src`.")
lines.append("Method: each check re-derives the value from `data/raw` (or, where noted, from a `data/clean` file whose raw source is in `data/MANIFEST.csv`) with code written for this check, not the project's scripts. 'Equal after rounding' is a match. One row below can cover a whole chart series (all its points).")
lines.append("")
lines.append(f"**Summary: {n} checks, {cnt.get('match', 0)} match, {cnt.get('mismatch', 0)} mismatch, {cnt.get('untraceable', 0)} untraceable, {cnt.get('not re-derived', 0)} not re-derived, {cnt.get('flag', 0)} flagged (wording, year or unit not stated).**")
lines.append("")
lines.append(head)
bad = [r for r in rows if r["status"] != "match"]
lines.append("## Mismatches, untraceable and flagged numbers")
lines.append("")
if not bad:
    lines.append("None.")
else:
    lines.append("| # | Status | Where | Shown | Re-derived | Raw file | Note |")
    lines.append("|---|---|---|---|---|---|---|")
    pri = {"mismatch": 0, "untraceable": 1, "flag": 2, "not re-derived": 3}
    for i, r in enumerate(sorted(bad, key=lambda r: (pri.get(r["status"], 9), order(r))), 1):
        lines.append(f"| {i} | {r['status']} | {cell(r['where'])} | {cell(r['shown'])} | {cell(r['derived'])} | {cell(r['raw'])} | {cell(r.get('note', ''))} |")
lines.append("")
lines.append("## Full table")
lines.append("")
cur = None
for r in rows:
    if r["block"] != cur:
        cur = r["block"]
        lines.append("")
        lines.append(f"### {cur}")
        lines.append("")
        lines.append("| Where | Shown | Re-derived | Raw file | Match | Note |")
        lines.append("|---|---|---|---|---|---|")
    lines.append(f"| {cell(r['where'])} | {cell(r['shown'])} | {cell(r['derived'])} | {cell(r['raw'])} | {r['status']} | {cell(r.get('note', ''))} |")
open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(OUT, n, cnt)
