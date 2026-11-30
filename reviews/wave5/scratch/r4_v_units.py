"""T5.1 r4: flag numbers whose year, window or unit is not stated.
Charts: empty units, rank without year, takeaway sentences with a number but no year/window in the sentence or the chart title.
Pages: sentences with a %/number but no year or window in the sentence, the previous sentence or the section heading."""
import json, re, glob, os
YEAR = re.compile(r"\b(19[5-9]\d|20[0-3]\d)\b")
NUM = re.compile(r"(?<![\w.])-?\d[\d,]*\.?\d*\s?(%|percent| per cent| points?| billion| million| times| of \d+)")
out = []
for p in sorted(glob.glob("charts/*.json")):
    c = json.load(open(p)); cid = c["id"]
    if not str(c.get("units") or "").strip():
        out.append(("chart", cid, "units field empty", ""))
    r = c.get("rank")
    if r and not r.get("year"):
        out.append(("chart", cid, "rank has no year", json.dumps(r)[:120]))
    ctx_has_year = bool(YEAR.search(" ".join(str(c.get(k) or "") for k in ("title", "subtitle", "takeaway"))) or (r and r.get("year")))
    for sent in re.split(r"(?<=[.!?])\s+", c.get("takeaway") or ""):
        if NUM.search(sent) and not ctx_has_year:
            out.append(("chart takeaway", cid, "number without year/window (no year in title, subtitle, takeaway or rank)", sent[:220]))
for p in sorted(glob.glob("content/*.md")):
    if p.endswith("README.md"):
        continue
    head = ""
    for para in open(p, encoding="utf-8").read().split("\n\n"):
        if para.startswith("#"):
            head = para; continue
        if para.startswith("[[chart") or para.startswith("|---"):
            continue
        if YEAR.search(para) or YEAR.search(head):
            continue
        sents = re.split(r"(?<=[.!?])\s+(?=[A-Z*])", para)
        for s in sents:
            if NUM.search(s):
                out.append(("page", os.path.basename(p), "number in a paragraph with no year/window and none in its heading", s[:220]))
with open("reviews/wave5/scratch/r4_v_units_out.txt", "w", encoding="utf-8") as f:
    for o in out:
        f.write(" | ".join(o) + "\n")
from collections import Counter
print(Counter((o[0], o[2]) for o in out))
for o in out[:80]:
    print(" | ".join(o))
