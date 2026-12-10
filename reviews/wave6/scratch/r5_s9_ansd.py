"""r5 s9 ANSD: parse the 45 BMSCE monthly bulletins (data/raw/ansd/bmsce_YYYY_MM.pdf) with pdfplumber word positions,
build 'most recently posted value for each month' series, and check s9-monthly-ramp, s9-monthly-tonnes and the ANSD
numbers in notes/takeaways. Independent code, read-only. Caches parsed rows in reviews/wave6/scratch/r5_ansd_rows.json.
Run: .venv/bin/python -I reviews/wave6/scratch/r5_s9_ansd.py"""
import glob
import json
import os
import re
import sys

import pdfplumber

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import Log, chart, close, RAW  # noqa: E402

SCR = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(SCR, sys.argv[1] if len(sys.argv) > 1 else "r5_ansd_rows.json")
if not os.path.exists(CACHE) and os.path.exists(os.path.join(SCR, "r5_ansd_rows.json")):
    json.dump(json.load(open(os.path.join(SCR, "r5_ansd_rows.json"))), open(CACHE, "w"), indent=0)  # seed from the main cache
TITLES = {"XV": ("exportations par produits regroup", "valeur fab"), "XW": ("exportations par produits regroup", "poids net"),
          "MV": ("importations par produits regroup", "valeur caf"), "MW": ("importations par produits regroup", "poids net")}
ROWS = {"CRUDE": [["HUILES", "BRUTES", "DE", "PETROLE"]], "OTHER": [["AUTRES", "PRODUITS", "PETROLIERS"], ["PRODUITS", "PETROLIERS"]], "LNG": [["GAZ", "NATUREL", "LIQUEFIE"], ["GAZ", "LIQUEFIES", "NATURELS"]], "TOTAL": [["TOTAL"]]}


def ym_add(y, m, k):
    t = y * 12 + (m - 1) + k
    return t // 12, t % 12 + 1


def parse_bulletin(path):
    y, m = map(int, re.findall(r"(\d{4})_(\d{2})", path)[0])
    cols = [ym_add(y, m, -12), ym_add(y, m, -3), ym_add(y, m, -2), ym_add(y, m, -1), (y, m)]
    out = {}
    import pypdf  # fast pre-filter: only pages that hold (or continue) the product tables
    rd = pypdf.PdfReader(path)
    keep = set()
    for i, p in enumerate(rd.pages):
        tx = (p.extract_text() or "").lower()
        if "produits regroup" in tx:
            keep |= {i, i + 1}
    with pdfplumber.open(path) as pdf:
        current = None
        for pi, pg in enumerate(pdf.pages):
            if pi not in keep:
                current = None
                continue
            words = sorted(pg.extract_words(x_tolerance=1, y_tolerance=2), key=lambda w: (w["top"], w["x0"]))
            lines, cur_ln, cur_top = [], [], None
            for w in words:  # cluster words into printed lines by vertical distance
                if cur_top is not None and w["top"] - cur_top > 2.0:
                    lines.append(cur_ln)
                    cur_ln = []
                if not cur_ln:
                    cur_top = w["top"]
                cur_ln.append(w)
            if cur_ln:
                lines.append(cur_ln)
            for ln in lines:
                ln = sorted(ln, key=lambda w: w["x0"])
                text = " ".join(w["text"] for w in ln).lower()
                if text.startswith("tableau"):
                    current = None
                    for t, (a, b) in TITLES.items():
                        if a in text and b in text:
                            current = t
                    continue
                if current is None:
                    continue
                toks = [w["text"] for w in ln]
                for r, labs in ROWS.items():
                    lab = next((lb for lb in labs if toks[:len(lb)] == lb), None)
                    if lab is not None and (r != "TOTAL" or len(toks) > 1):
                        nums = ln[len(lab):]
                        groups, cur, prev = [], [], None
                        for w in nums:
                            if prev is not None and w["x0"] - prev["x1"] > 5:
                                groups.append(cur)
                                cur = []
                            cur.append(w["text"])
                            prev = w
                        if cur:
                            groups.append(cur)
                        vals = []
                        for g in groups[:5]:
                            s = "".join(g)
                            vals.append(None if s in ("-", "–") else float(s.replace(",", ".")) if re.fullmatch(r"-?[\d.,]+", s) else s)
                        if (current, r) not in out:  # first occurrence in the table
                            out[(current, r)] = {f"{c[0]}-{c[1]:02d}": v for c, v in zip(cols, vals)}
    return {f"{k[0]}|{k[1]}": v for k, v in out.items()}


files = sorted(glob.glob(os.path.join(RAW, "ansd", "bmsce_*.pdf")))
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
for f in files:
    b = os.path.basename(f)
    if b not in cache:
        cache[b] = parse_bulletin(f)
        json.dump(cache, open(CACHE, "w"), indent=0)
print("bulletins parsed:", len(cache))


import pandas as _pd  # noqa: E402

_man = _pd.read_csv(os.path.join(os.getcwd(), "data", "MANIFEST.csv"))
POSTED = {}
for _f, _u in zip(_man.iloc[:, 0].astype(str), _man.iloc[:, 2].astype(str)):
    _m = re.search(r"files/(\d{4}-\d{2})/", _u)
    if "ansd/bmsce_" in _f and _m:
        POSTED[os.path.basename(_f)] = _m.group(1)  # the site's upload folder = posting month


def latest(table, row):
    """month -> value from the most recently POSTED bulletin (upload month in the manifest URL, ties broken by bulletin month)
    that prints the month in that row."""
    best = {}
    for b in sorted(cache, key=lambda k: (POSTED.get(k, "0000-00"), k)):  # ascending posting month, later overwrites
        d = cache[b].get(f"{table}|{row}")
        if not d:
            continue
        for mo, v in d.items():
            best[mo] = (v, b)
    return best


L = Log("s9_monthly")  # new block name: an older background run still writes the stale 's9_ansd' output, which the report skips
crude_v, other_v, lng_v, tot_v = latest("XV", "CRUDE"), latest("XV", "OTHER"), latest("XV", "LNG"), latest("XV", "TOTAL")
crude_w, lng_w, other_w = latest("XW", "CRUDE"), latest("XW", "LNG"), latest("XW", "OTHER")
imp_w = latest("MW", "CRUDE")


def series_ref(d, scale=1000.0):
    return {mo: (None if v is None else v / scale) for mo, (v, b) in d.items()}


def cmp(cid, s, ref, label):
    bad = []
    n = 0
    for x, y in zip(s["x"], s["y"]):
        r = ref.get(x, "absent")
        if y is None:  # blank on the chart: ANSD prints no line or '-' (nil)
            if r not in (None, "absent", 0, 0.0):
                bad.append((x, y, r))
            continue
        if r is None:  # ANSD '-' means nil, shown as 0 on the chart
            r = 0.0
        if r == "absent" or not close(y, r, dec=3):
            bad.append((x, y, r))
        else:
            n += 1
    L.add(f"{cid} / {label}", f"{len(s['x'])} months", bad[:6] or f"all {n} values equal (blanks match)", "data/raw/ansd/bmsce_*.pdf (Tableaux 11, 12, 16; latest posting per month)", not bad)
    return bad


c = chart("s9-monthly-ramp")
cmp("s9-monthly-ramp", c["data"]["series"][0], series_ref(crude_v), "crude oil, billion FCFA")
cmp("s9-monthly-ramp", c["data"]["series"][1], series_ref(lng_v), "LNG, billion FCFA")
cmp("s9-monthly-ramp", c["data"]["series"][2], series_ref(other_v), "other petroleum products, billion FCFA")
c = chart("s9-monthly-tonnes")
cmp("s9-monthly-tonnes", c["data"]["series"][0], series_ref(crude_w), "crude exports, thousand tonnes")
cmp("s9-monthly-tonnes", c["data"]["series"][1], series_ref(lng_w), "LNG exports, thousand tonnes")
cmp("s9-monthly-tonnes", c["data"]["series"][2], series_ref(imp_w), "crude imports, thousand tonnes")


def v(d, mo):
    x = d.get(mo, (None, None))[0]
    return 0.0 if x is None else x


def ysum(d, months):
    return sum(v(d, mo) for mo in months)


M = lambda y, a, b: [f"{y}-{k:02d}" for k in range(a, b + 1)]  # noqa: E731
cr25 = [v(crude_v, mo) / 1000 for mo in M(2025, 1, 12)]
share25 = 100 * (ysum(crude_v, M(2025, 1, 12)) + ysum(lng_v, M(2025, 1, 12))) / ysum(tot_v, M(2025, 1, 12))
share26 = 100 * (ysum(crude_v, M(2026, 1, 9)) + ysum(lng_v, M(2026, 1, 9))) / ysum(tot_v, M(2026, 1, 9))
first10 = next(mo for mo in sorted(crude_v) if mo >= "2023-06" and v(tot_v, mo) and v(crude_v, mo) / v(tot_v, mo) > 0.10)
L.add("s9-monthly-ramp takeaway / crude near zero until Sep 2024; 2025 cargo months 36 to 303 bn; crude+LNG 28.3% of 2025 exports, 34.5% Jan-Sep 2026", "Sep 2024; 36-303; 28.3; 34.5",
      f"first month crude > 10% of exports {first10}; 2025 min {min(cr25):.1f} max {max(cr25):.1f}; {share25:.2f}; {share26:.2f}", "ANSD bulletins (values)",
      first10 == "2024-09" and close(36, min(cr25), dec=0) and close(303, max(cr25), dec=0) and close(28.3, share25, dec=1) and close(34.5, share26, dec=1))
pre23 = ysum(crude_v, M(2023, 6, 12)) / 1000
pre24 = ysum(crude_v, M(2024, 1, 5)) / 1000
uv = lambda dv, dw, mo: (1000 * v(dv, mo) / v(dw, mo)) if v(dw, mo) else float("nan")  # noqa: E731  FCFA per kg = million FCFA / thousand kg * 1000
lng_first = next(mo for mo in sorted(lng_v) if v(lng_v, mo) > 0)
L.add("s9-monthly-ramp note / pre-first-oil crude 10.7 bn (Jun-Dec 2023), 8.4 bn (Jan-May 2024); Jun-Aug 2024 2.2, 0.2, 0.5; Sep 2024 117.5 bn and 333 kt; Jul 2024 other products 163.5 bn at 549 FCFA/kg vs 556 (Jun), 553 (Aug), crude Sep 2024 353; LNG first positive May 2025",
      "10.7, 8.4; 2.2/0.2/0.5; 117.5, 333; 163.5, 549, 556, 553, 353; May 2025",
      f"{pre23:.2f}, {pre24:.2f}; {v(crude_v,'2024-06')/1000:.2f}/{v(crude_v,'2024-07')/1000:.2f}/{v(crude_v,'2024-08')/1000:.2f}; {v(crude_v,'2024-09')/1000:.2f}, {v(crude_w,'2024-09')/1000:.1f}; "
      f"{v(other_v,'2024-07')/1000:.2f}, {uv(other_v,other_w,'2024-07'):.0f}, {uv(other_v,other_w,'2024-06'):.0f}, {uv(other_v,other_w,'2024-08'):.0f}, {uv(crude_v,crude_w,'2024-09'):.0f}; LNG first {lng_first} ({v(lng_v,lng_first)/1000:.1f} bn, {v(lng_w,lng_first)/1000:.0f} kt)",
      "ANSD bulletins", close(10.7, pre23, dec=1) and close(8.4, pre24, dec=1) and close(2.2, v(crude_v, "2024-06") / 1000, dec=1) and close(0.2, v(crude_v, "2024-07") / 1000, dec=1)
      and close(0.5, v(crude_v, "2024-08") / 1000, dec=1) and close(117.5, v(crude_v, "2024-09") / 1000, dec=1) and close(333, v(crude_w, "2024-09") / 1000, dec=0)
      and close(163.5, v(other_v, "2024-07") / 1000, dec=1) and close(549, uv(other_v, other_w, "2024-07"), dec=0) and close(556, uv(other_v, other_w, "2024-06"), dec=0)
      and close(553, uv(other_v, other_w, "2024-08"), dec=0) and close(353, uv(crude_v, crude_w, "2024-09"), dec=0) and lng_first == "2025-05"
      and close(9.0, v(lng_v, lng_first) / 1000, dec=1) and close(36, v(lng_w, lng_first) / 1000, dec=0), "unit values computed as value / net weight from the same postings")
t25 = ysum(crude_w, M(2025, 1, 12)) / 1e6
v25 = ysum(crude_v, M(2025, 1, 12)) / 1000
w26, w25 = ysum(crude_w, M(2026, 1, 9)) / 1e6, ysum(crude_w, M(2025, 1, 9)) / 1e6
val26, val25 = ysum(crude_v, M(2026, 1, 9)), ysum(crude_v, M(2025, 1, 9))
uvr = (val26 / (w26 * 1e6)) / (val25 / (w25 * 1e6)) - 1
imps = [ysum(imp_w, M(yy, 1, 12)) / 1e6 for yy in (2023, 2024, 2025)]
L.add("s9-monthly-tonnes takeaway+note / 2025 crude 5.12 Mt (1,528 bn FCFA); Jan-Sep 2026 4.29 Mt vs 3.79 Mt (+13.1%), value +33.0%, value per kg +17.5%; refinery crude imports 1.32, 1.18, 1.42 Mt (2023-2025)",
      "5.12, 1528, 4.29, 3.79, 13.1, 33.0, 17.5, 1.32, 1.18, 1.42",
      f"{t25:.3f}, {v25:.1f}, {w26:.3f}, {w25:.3f}, {100*(w26/w25-1):.2f}%, {100*(val26/val25-1):.2f}%, {100*uvr:.2f}%, {[round(x, 3) for x in imps]}", "ANSD bulletins (weights and values)",
      close(5.12, t25, dec=2) and close(1528, v25, dec=0) and close(4.29, w26, dec=2) and close(3.79, w25, dec=2) and close(13.1, 100 * (w26 / w25 - 1), dec=1) and close(33.0, 100 * (val26 / val25 - 1), dec=1)
      and close(17.5, 100 * uvr, dec=1) and all(close(a, b, dec=2) for a, b in zip([1.32, 1.18, 1.42], imps)))
# December 2025 total exports: two posted versions
dec = [(b, cache[b].get("XV|TOTAL", {}).get("2025-12")) for b in sorted(cache) if cache[b].get("XV|TOTAL", {}).get("2025-12") is not None]
decc = [(b, cache[b].get("XV|CRUDE", {}).get("2025-12"), cache[b].get("XV|OTHER", {}).get("2025-12"), cache[b].get("XV|LNG", {}).get("2025-12")) for b in sorted(cache) if cache[b].get("XV|CRUDE", {}).get("2025-12") is not None]
oil = {(a, (b2 or 0) + (c2 or 0)) for _, a, b2, c2 in decc}
used = tot_v.get("2025-12", (None, None))
L.add("s9-monthly-ramp note / December 2025 total exports exist in two posted versions; chart uses the one posted in June 2026 (the most recent); oil lines agree in both", "two versions; June 2026 posting used",
      f"total by bulletin (posting month) {[(b, POSTED.get(b), x) for b, x in dec]}; oil lines (crude, other, LNG) {decc}; crude and other+LNG identical across postings: {len(oil) == 1}; most recent posting {used[1]} ({POSTED.get(used[1])}) total {used[0]}",
      "ANSD bulletins 2025_12 .. 2026_03 + upload months from data/MANIFEST.csv URLs", len({x for _, x in dec}) == 2 and len(oil) == 1 and POSTED.get(used[1]) == "2026-06",
      "the first posting (bulletin 2025_12) counts LNG inside 'other petroleum products'; later postings split it out, so crude and other+LNG are what must agree")
L.dump()
