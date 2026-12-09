"""Does any saved WTO or World Bank file say when Senegal ratified the AfCFTA, or whether it trades under it?

Read only. Untrusted downloaded data, so run with -I:
  .venv/bin/python -I reviews/fix/scratch/F-20261208-1/scan_wto_wb_afcfta.py
Part 1: the WTO RTA export, sheet "RTA Changes" and sheet "AllRTAs", rows naming the AfCFTA.
Part 2: every PDF, HTML, TXT and CSV under data/raw/wto*, data/raw/worldbank and research/, searched for the AfCFTA
near Senegal, ratification or trading words. Prints file, page and a short context.
"""
import html
import pathlib
import re
import sys

import pandas as pd

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path.cwd()

# ---------------------------------------------------------------- part 1
for x in sorted((ROOT / "data/raw").glob("wto*/**/*AllRTA*.xlsx")):
    print(f"=== {x.relative_to(ROOT)}")
    for sheet, df in pd.read_excel(x, sheet_name=None, dtype=str).items():
        hit = df[df.apply(lambda r: r.astype(str).str.contains("Continental Free Trade|AfCFTA", case=False).any(), axis=1)]
        print(f"sheet {sheet!r}: {len(df)} rows, {len(hit)} naming the AfCFTA")
        for _, r in hit.iterrows():
            d = {k: v for k, v in r.to_dict().items() if isinstance(v, str) and v.strip()}
            print("   ", d)

# ---------------------------------------------------------------- part 2
AFC = re.compile(r"AfCFTA|ZLECAf|Continental Free Trade", re.I)
NEAR = re.compile(r"Senegal|S[ée]n[ée]gal|ratif|Guided Trade|domesticat|gazett|trading under|commenced trading", re.I)


def texts(p: pathlib.Path):
    s = p.suffix.lower()
    if s == ".pdf":
        from pypdf import PdfReader
        try:
            for i, pg in enumerate(PdfReader(str(p)).pages, 1):
                yield i, re.sub(r"\s+", " ", pg.extract_text() or "")
        except Exception as exc:  # a broken file is reported, not fatal
            print(f"   could not read {p.name}: {exc}")
    elif s in (".html", ".htm", ".txt", ".csv", ".md"):
        raw = p.read_text(encoding="utf-8", errors="replace")
        if s in (".html", ".htm"):
            raw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
            raw = html.unescape(re.sub(r"(?s)<[^>]+>", " ", raw))
        yield 0, re.sub(r"\s+", " ", raw)


folders = [d for d in (ROOT / "data/raw").iterdir() if d.is_dir() and (d.name.startswith("wto") or d.name == "worldbank")]
folders.append(ROOT / "research")
for d in sorted(folders):
    for p in sorted(d.rglob("*")):
        if not p.is_file():
            continue
        for pno, t in texts(p):
            for m in AFC.finditer(t):
                win = t[max(0, m.start() - 300): m.end() + 300]
                if NEAR.search(win):
                    print(f"--- {p.relative_to(ROOT)} page {pno}: ...{win}...")
print("done")
