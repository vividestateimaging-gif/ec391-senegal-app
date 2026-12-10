"""r5_cc_extra.py (T6.3-T5.2 run 3): follow-up source checks for gaps left by run 2. Read-only on data/.
Accent- and case-insensitive search where the earlier exact search failed.
Run from the repo root: .venv/bin/python reviews/wave6/scratch/r5_cc_extra.py
Output: reviews/wave6/scratch/r5_cc_extra.txt
"""
import os
import sys
import unicodedata
import warnings

warnings.filterwarnings("ignore")
import logging
logging.disable(logging.CRITICAL)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r5_cc_sources as base  # noqa: E402

out = []


def fold(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.casefold()


def search(label, relpath, terms, width=170, maxn=3):
    path = os.path.join(base.ROOT, relpath)
    out.append("=" * 90)
    out.append(f"{label}  [{relpath}]")
    if not os.path.exists(path):
        out.append("  !! FILE MISSING")
        return
    pages = base.read_text(path)
    for term in terms:
        ft = fold(term)
        n = 0
        for i, p in enumerate(pages):
            t = base.norm(p)
            f = fold(t)
            start = 0
            while n < maxn:
                j = f.find(ft, start)
                if j < 0:
                    break
                pg = f"p{i+1}" if len(pages) > 1 else ""
                out.append(f"  [{term}] {pg}: ...{t[max(0, j-width): j+len(term)+width]}...")
                start = j + 1
                n += 1
            if n >= maxn:
                break
        if n == 0:
            out.append(f"  [{term}] NOT FOUND (accent/case-insensitive)")


# 1. ANSD bulletins: LNG line (case/accent-insensitive)
for ym in ("2025_04", "2025_05", "2025_06"):
    search(f"ANSD BMSCE {ym}", f"data/raw/ansd/bmsce_{ym}.pdf", ["gaz naturel", "GNL", "liquefie", "gaz "], maxn=4)
# 2. WTO TPR 2017 WAEMU report: peaks wording
search("WTO TPR 2017 WAEMU report, peaks", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf",
       ["peak", "Table 3.7", "3.43.", "3.40."], maxn=3, width=260)
# 3. IMF CR 19/28 Table 1 owners
search("IMF CR 19/28 Table 1", "data/raw/imf/country-reports/CR19-28_2019-01_senegal_selected-issues.pdf",
       ["Cairn (40", "Cairn Energy (40", "FAR (15", "Woodside (35", "Table 1", "35."], maxn=2, width=300)
# 4. WIR 2026 p138 continuation (2024 reference price) and Socially Responsible regime
search("UNCTAD WIR 2026", "data/raw/unctad_wir/t17_unctad_wir2026_en.pdf",
       ["reference price", "Socially Responsible", "declared price", "index"], maxn=2, width=300)
# 5. WB overview: president
search("WB Senegal overview", "data/raw/worldbank/T1.6/wb_senegal_country_overview.html",
       ["Faye", "Diomaye", "President", "elected", "gateway", "landlocked", "quarter", "0.3"], maxn=2, width=250)
# 6. WTO TPR 2017 Senegal annex: mining 25%, fisheries licence, price-trigger tax, exemptions share, freezes
search("WTO TPR 2017 Senegal annex", "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf",
       ["25%", "problematic", "Table 3.2 Products", "gold", "arms and", "safeguard"], maxn=2, width=260)
search("WB MPO April 2026 current account", "data/raw/worldbank/docs/WB_MPO_Senegal_April2026.pdf",
       ["current account", "CAD"], maxn=3, width=260)
search("UNCTAD IIA TIPs (free movement protocol)", "data/raw/unctad_iia/senegal_iia_navigator_tips.csv",
       ["Free Movement", "Investment Protocol", "Framework Agreement"], maxn=3, width=250)
# 7. UNCTAD IIA: AfCFTA Investment Protocol date
import glob
for f in sorted(glob.glob(os.path.join(base.ROOT, "data/raw/unctad_iia/**/*"), recursive=True)):
    if os.path.isfile(f) and f.lower().endswith((".csv", ".html", ".htm", ".txt", ".json")):
        rel = os.path.relpath(f, base.ROOT)
        search("UNCTAD IIA file", rel, ["Investment Protocol", "19/02/2023", "2023-02-19", "19 February 2023"], maxn=2, width=200)
# 8. WTO RTA xlsx: EPA West Africa, AfCFTA, ECOWAS rows (all columns)
out.append("=" * 90)
out.append("WTO RTA export rows (all columns)")
try:
    import pandas as pd
    xl = os.path.join(base.ROOT, "data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx")
    df = pd.read_excel(xl)
    col = [c for c in df.columns if "name" in str(c).lower()][0]
    mask = df[col].astype(str).str.contains("African Continental|WAEMU|West African Economic|ECOWAS|West Africa|Lom|Yaound|Cotonou", case=False, regex=True)
    for _, row in df[mask].iterrows():
        out.append("  ROW: " + " | ".join(f"{c}={row[c]}" for c in df.columns if str(row[c]) not in ("nan", "NaT")))
except Exception as e:  # noqa: BLE001
    out.append(f"  !! {e!r}")
# 9. WB news release 1980
search("WB news release 1980", "data/raw/worldbank/T1.6/wb_sal1_news_release_1980.pdf",
       ["December", "1980", "first", "West Africa", "structural adjustment"], maxn=3, width=260)
# 10. WTO TPR 2003 .doc crude scan for coastline and Cape Verde
p = os.path.join(base.ROOT, "data/raw/wto/T1.6/wto_tpr_s119_ch1_senegal_2003.doc")
out.append("=" * 90)
out.append("WTO TPR 2003 chapter I (.doc crude scan, folded)")
if os.path.exists(p):
    import re
    b = open(p, "rb").read()
    for enc in ("latin-1", "utf-16-le"):
        txt = b.decode(enc, errors="replace")
        txt = re.sub(r"[^\x20-\x7e\xa0-\xff]", " ", txt)
        f = fold(txt)
        for t in ["700", "coast", "verde", "exclusive economic", "180", "enclave", "tropical", "sahel"]:
            n = 0
            start = 0
            while n < 2:
                j = f.find(fold(t), start)
                if j < 0:
                    break
                seg = re.sub(r"\s+", " ", txt[max(0, j-150): j+200])
                out.append(f"  [{t}] ({enc}): ...{seg}...")
                start = j + 1
                n += 1
            if n == 0:
                out.append(f"  [{t}] ({enc}) NOT FOUND")
else:
    out.append("  !! FILE MISSING")

with open(os.path.join(HERE, "r5_cc_extra.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print("wrote", len(out), "lines")
