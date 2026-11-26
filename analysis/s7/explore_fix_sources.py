"""Print-only check of the saved WTO and World Bank PDFs behind fix F-20261125-4 (nothing is written).

Shows, page by page, the passages the fix rests on:
  - the WTO factual presentation of the WAEMU customs union (the 40% origin rule)
  - the 2017 WTO Trade Policy Review, WAEMU common report, para 3.35 (the 30% origin rule)
  - the 2017 WTO Trade Policy Review, Senegal annex, paras 3.42 to 3.45 (free export enterprises and zones)
  - the March 2004 IMF and IDA HIPC completion point document, page 1 (staff recommendation date)

Run: .venv/bin/python -I analysis/s7/explore_fix_sources.py   (-I because it reads downloaded PDFs)
"""
from __future__ import annotations

import pathlib
import re
import sys

from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = {
    "factual": ROOT / "data/raw/wto_docs/WTO_RTA_factual_presentation_WAEMU.pdf",
    "w3": ROOT / "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_main_waemu_2017_s362-00_e.pdf",
    "w2": ROOT / "data/raw/wto/t17_wto_tpr_WT-TPR-S-362_annex7_senegal_2017_s362-07_e.pdf",
    "hipc": ROOT / "data/raw/worldbank/T1.6/wb_hipc_completion_point_2004.pdf",
}


def pages(path: pathlib.Path) -> list[str]:
    return [re.sub(r"[ \t]+", " ", p.extract_text() or "") for p in PdfReader(str(path)).pages]


def show(key: str, pattern: str, width: int = 1800) -> None:
    pg = pages(FILES[key])
    hits = [(i, m.start()) for i, t in enumerate(pg) for m in re.finditer(pattern, t)]
    print(f"\n===== {key}: /{pattern}/ -> {len(hits)} hit(s) on PDF pages {[i + 1 for i, _ in hits]}")
    for i, pos in hits[:3]:
        print(f"--- PDF page {i + 1}")
        print(pg[i][max(0, pos - 200):pos + width])


def main() -> int:
    for k, p in FILES.items():
        print(k, p.relative_to(ROOT), "exists" if p.exists() else "MISSING")
    print("\n===== factual: PDF page 1 and the start of page 2")
    fp = pages(FILES["factual"])
    print(fp[0][:3500])
    print("--- page 2 start")
    print(fp[1][:900])
    show("w2", r"\n3\.4\.?\s", 1500)
    show("factual", r"40 ?%")
    show("w3", r"3\.35\.?\s")
    show("w2", r"3\.42\.?\s", 4500)
    show("w2", r"\n3\.43\.?\s", 6000)
    show("w2", r"re-export 80", 600)
    show("w3", r"Table 3\.5 ", 2500)
    # any count of zone or free-export firms, jobs or exports anywhere in the annex
    text = " ".join(pages(FILES["w2"]))
    for pat in (r"[^.]{0,250}\b(free export enterprises?|EFE|ZESI|ZES|Diass|free zone)\b[^.]{0,250}\.",):
        hits = [m.group(0) for m in re.finditer(pat, text)]
        print(f"\n===== w2 sentences naming a zone regime: {len(hits)}")
        for h in hits:
            if re.search(r"\d", h):
                print("-", re.sub(r"\s+", " ", h).strip())
    print("\n===== w2: every number followed within three words by firms, companies, jobs, workers or exports")
    for i, pg in enumerate(pages(FILES["w2"])):
        t = re.sub(r"\s+", " ", pg)
        for m in re.finditer(r"\b\d[\d,.]*\s?%?(?:\s+\S+){0,3}?\s+(?:approved\s+)?(?:enterprises|firms|companies|"
                             r"jobs|workers|employees|exports)\b", t):
            print(f"p{i + 1}: ...{t[max(0, m.start() - 80):m.end() + 40]}...")
    show("hipc", r"March 26, 2004", 900)
    return 0


if __name__ == "__main__":
    sys.exit(main())
