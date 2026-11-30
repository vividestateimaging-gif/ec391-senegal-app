"""Read-only check of verify-report F3 against the saved raw files (fix F-20261129-9).

1. The WTO RTA database exports (two saved copies): WAEMU's row (RTA ID 97), its type and dates.
2. The BCEAO chronology PDF (Oct 2025 edition): every passage that mentions a customs union ("union douanière"),
   with the PDF page, the printed page number and the year labels printed on that page, so we can see which
   year row each passage sits in.
3. data/clean/policy_agreements.csv row 688 and data/clean/policy_case_facts.csv row waemu_customs_union,
   and config/peers.json bloc_facts WAEMU, side by side.

Nothing is written. Run from the repo root with -I, because it reads downloaded files:
    .venv/bin/python -I reviews/fix/scratch/F-20261129-9/check_f3_sources.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

REPO = Path(__file__).resolve().parents[4]
WTO_FILES = ["data/raw/wto/t17_wto_rtais_AllRTAList_export_2026-11-07.xlsx",
             "data/raw/wto_rta/WTO_RTA_AllRTAs_export_2026-11-07.xlsx"]
CHRONO_FILES = ["data/raw/bceao/BCEAO_Chronologie_UMOA_ed_oct_2025.pdf",
                "data/raw/bceao/t17_bceao_chronologie_evenements_BCEAO_UMOA_ed_oct2025.pdf",
                "data/raw/bceao/T1.6/bceao_chronologie_bceao_umoa_oct2025.pdf"]


def wto() -> None:
    for f in WTO_FILES:
        p = REPO / f
        if not p.exists():
            print(f"[WTO] missing {f}")
            continue
        xl = pd.ExcelFile(p)
        print(f"[WTO] {f}: sheets {xl.sheet_names}")
        df = xl.parse(xl.sheet_names[0], dtype=str)
        idcol = [c for c in df.columns if "RTA ID" in str(c) or str(c).strip().lower() in ("rta id", "id")]
        if not idcol:
            print("   columns:", list(df.columns)[:20])
            continue
        r = df[df[idcol[0]].str.strip() == "97"]
        for _, row in r.iterrows():
            for k, v in row.items():
                if pd.notna(v) and any(w in str(k) for w in ("Name", "Type", "Date", "Status", "Coverage",
                                                             "Notification", "RTA ID")):
                    print(f"   {k}: {v}")


def chrono() -> None:
    for f in CHRONO_FILES:
        p = REPO / f
        if not p.exists():
            print(f"[BCEAO] missing {f}")
            continue
        import hashlib
        print(f"[BCEAO] {f} sha256 {hashlib.sha256(p.read_bytes()).hexdigest()[:16]}")
    p = REPO / CHRONO_FILES[0]
    reader = PdfReader(str(p))
    print(f"[BCEAO] {CHRONO_FILES[0]}: {len(reader.pages)} PDF pages")
    for i, pg in enumerate(reader.pages, start=1):
        raw = pg.extract_text() or ""
        if not re.search(r"union\s+douani", raw, flags=re.I):
            continue
        years = re.findall(r"^\s*((?:19|20)\d{2})\s*$", raw, flags=re.M)
        printed = re.search(r"^\s*(\d{1,3})\s*$", raw, flags=re.M)
        flat = re.sub(r"\s+", " ", raw)
        print(f"\n--- PDF page {i} (printed page {printed.group(1) if printed else '?'}), year labels on the page: {years}")
        for m in re.finditer(r"union\s+douani\w*", flat, flags=re.I):
            a, b = max(0, m.start() - 420), min(len(flat), m.end() + 160)
            print("   ..." + flat[a:b] + "...")


def clean() -> None:
    ag = pd.read_csv(REPO / "data/clean/policy_agreements.csv", dtype=str, keep_default_na=False)
    r = ag[ag["desta_number"] == "688"].iloc[0]
    print("\n[clean] policy_agreements.csv 688:",
          {k: r[k] for k in ("agreement", "wto_rta_id", "wto_type", "wto_status", "wto_signature_goods",
                             "wto_in_force_goods", "status_note", "status_source")})
    cf = pd.read_csv(REPO / "data/clean/policy_case_facts.csv", dtype=str, keep_default_na=False).set_index("fact_id")
    print("[clean] policy_case_facts.csv waemu_customs_union:", dict(cf.loc["waemu_customs_union"]))
    bf = json.loads((REPO / "config/peers.json").read_text(encoding="utf-8"))["bloc_facts"]["WAEMU"]
    print("[config] peers.json bloc_facts WAEMU:", bf)


if __name__ == "__main__":
    wto()
    chrono()
    clean()
