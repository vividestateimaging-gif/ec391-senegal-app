"""T5.2-r4 pass 3: (a) WTO RTA export and DESTA rows for Senegal's agreements, (b) the class
gravity deck's benchmark numbers (read-only, Cayden's iCloud class folder), (c) a few more exact
quotes from the cached source texts.
Run from the repo root: .venv/bin/python -I reviews/wave5/scratch/r4_t52_pass3.py
Writes reviews/wave5/scratch/r4_t52_doc/_pass3.md
"""
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "reviews" / "wave5" / "scratch" / "r4_t52_doc"
out = ["# pass 3", ""]

# (a) WTO RTA export
try:
    xl = pd.read_excel(RAW / "wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx", sheet_name=None, dtype=str)
    for sh, df in xl.items():
        out.append(f"## WTO RTA export sheet {sh}: {df.shape}, columns {list(df.columns)[:14]}")
        mask = df.astype(str).apply(lambda r: r.str.contains(r"ECOWAS|WAEMU|West African|African Continental|AfCFTA|Senegal", case=False, na=False).any(), axis=1)
        for _, r in df[mask].iterrows():
            out.append("- " + " | ".join(f"{k}={v}" for k, v in r.items() if isinstance(v, str) and v and v != "nan")[:1200])
        out.append("")
except Exception as e:
    out.append(f"RTA export failed: {e}")

# (a2) DESTA list and indices for Senegal treaties
try:
    lst = pd.read_csv(RAW / "desta/desta_list_of_treaties_02_03.csv", dtype=str)
    out.append(f"## DESTA list columns: {list(lst.columns)}")
    m = lst.astype(str).apply(lambda r: r.str.contains(r"ECOWAS|WAEMU|UEMOA|African Continental|AfCFTA|Economic Community of West", case=False, na=False).any(), axis=1)
    for _, r in lst[m].iterrows():
        out.append("- " + " | ".join(f"{k}={v}" for k, v in r.items() if isinstance(v, str) and v and v != "nan")[:900])
    idx = pd.read_csv(RAW / "desta/desta_indices_version_02_03.csv", dtype=str)
    out.append(f"## DESTA indices columns: {list(idx.columns)}")
    m2 = idx.astype(str).apply(lambda r: r.str.contains(r"ECOWAS|WAEMU|UEMOA|African Continental|AfCFTA|Economic Community of West", case=False, na=False).any(), axis=1)
    for _, r in idx[m2].iterrows():
        out.append("- " + " | ".join(f"{k}={v}" for k, v in r.items() if isinstance(v, str) and v and v != "nan")[:900])
    out.append("")
except Exception as e:
    out.append(f"DESTA failed: {e}")

# (b) class gravity deck
deck = Path.home() / "Library/Mobile Documents/com~apple~CloudDocs/School (Jun sem 1) working icloud/EC391 - International Trade/materials/Class Material- Lecture notes and readings/7. Geography as Source of Comparative Advantage- Gravity/lecture notes gravity/51 CAS_EC_391_gravity.pdf"
out.append(f"## class deck exists: {deck.exists()}")
if deck.exists():
    try:
        from pypdf import PdfReader
        rd = PdfReader(str(deck))
        out.append(f"pages: {len(rd.pages)}")
        for i in (7, 8, 9, 26, 27, 28):
            if i - 1 < len(rd.pages):
                t = re.sub(r"\s+", " ", rd.pages[i - 1].extract_text() or "")
                out.append(f"- slide/page {i}: {t[:1500]}")
    except Exception as e:
        out.append(f"deck read failed: {e}")
out.append("")

# (c) extra exact quotes from cached texts
WS = re.compile(r"\s+")


def cached(key):
    p = OUT / f"{key}.txt"
    return p.read_text() if p.exists() else ""


def ctx(text, m, w=300):
    a, b = max(0, m.start() - w), min(len(text), m.end() + w)
    pg = text.rfind("[[page ", 0, m.start())
    page = ""
    if pg >= 0:
        pm = re.match(r"\[\[page (\d+)\]\]", text[pg:pg + 20])
        if pm:
            page = f" (pdf page {pm.group(1)})"
    return "..." + WS.sub(" ", text[a:b]) + "..." + page


EXTRA = [
    ("tpr_waemu", "CET entered into force 1 January 2015 (para 3.40)", r"(entered into force|applied|in force|implement\w*)[^.]{0,120}1 January 2015|1 January 2015[^.]{0,120}(CET|common external tariff)|3\.40\."),
    ("tpr_waemu", "para 3.43 five bands 0 5 10 20 35", r"3\.43\.|five[- ]band|0%, 5%, 10%, 20% and 35%|35% for"),
    ("tpr_waemu", "para 2.11 2.12 single market", r"2\.11\.|2\.12\."),
    ("imf_cr1928", "Table 3 hydrocarbon revenue 0.5 0.9 1.6", r"Table 3\.|Hydrocarbon revenue|hydrocarbon revenue"),
    ("imf_cr1928", "para 35 quote peak production in 2030", r"peak production in 2030|around 3 percent of GDP"),
    ("tpr_sen", "PSE 2035 upper middle income", r"2035|upper[- ]middle|Plan S[ée]n[ée]gal [EÉ]mergent|Emerging Senegal"),
    ("wb_cpf", "SNE reservoir 473 million barrels", r"SNE reservoir[^.]{0,400}"),
    ("wb_db_statement", "exact quote reported internally in June 2020", r"[^.]{0,250}reported internally[^.]{0,250}"),
    ("wto_tpr2003", "EEZ 180,000 km2", r"exclusive economic z[^.]{0,120}"),
    ("tpr_sen", "para 3.19 115 lines above bound", r"115[^.]{0,200}|3\.19\."),
    ("tpr_sen", "para 3.59 poultry 2005", r"3\.59\.|avian|poultry[^.]{0,200}"),
    ("tpr_sen", "para 2.30 APIX, footnote 20 EFE", r"2\.30\.|APIX[^.]{0,200}"),
    ("tpr_sen", "para 2.33 2.34 2.35 zones", r"2\.3[345]\."),
    ("tpr_sen", "para 3.38 3.39 groundnut scrap", r"3\.3[89]\."),
    ("tpr_sen", "para 4.23 4.27 fisheries", r"4\.2[37]\."),
    ("tpr_sen", "para 3.26 3.27 3.28 3.31 licensing, freezes, TCI", r"3\.2[678]\.|3\.31\."),
    ("tpr_sen", "para 3.42 main tools", r"3\.42\."),
    ("tpr_sen", "para 3.44 exemptions", r"3\.44\."),
    ("tpr_sen", "para 2.28 BITs", r"2\.28\."),
    ("tpr_sen", "para 4.31 mining stake", r"4\.31\."),
    ("tpr_sen", "constitution January 2001 exact", r"[^.]{0,200}2001[^.]{0,200}"),
    ("wir2026", "p.111 LDCs new cases", r"least developed countries[^.]{0,250}(case|arbitration)|(case|arbitration)[^.]{0,250}least developed countries"),
    ("wir2026", "financial centres list", r"financial centres[^.]{0,500}"),
    ("wir2026", "United Kingdom large market and hub", r"United Kingdom[^.]{0,250}(hub|market)|(hub|market)[^.]{0,250}United Kingdom"),
    ("wir2019", "export processing zones early Senegal", r"Senegal[^.]{0,300}"),
    ("bceao_bulletin_sep26", "Tableau 2.3.2.1 inflation by country", r"2\.3\.2\.1|Inflation[^.]{0,300}"),
    ("afcfta_status", "Senegal in stage 5 (adopted not domesticated), not in stage 3 or 4", r"[EÉ]tape 0[345][^—]{0,900}"),
]
for key, label, pat in EXTRA:
    t = cached(key)
    ms = list(re.compile(pat, re.I).finditer(t))
    out.append(f"## {key} | {label} | matches {len(ms)}")
    last = -10_000
    n = 0
    for m in ms:
        if m.start() - last < 400:
            continue
        out.append(f"- {ctx(t, m)}")
        last = m.end()
        n += 1
        if n >= 5:
            break
    out.append("")
(OUT / "_pass3.md").write_text("\n".join(out))
print("\n".join(l for l in out if l.startswith("## ")))
